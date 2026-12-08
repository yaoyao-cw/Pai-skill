"""Regression tests for cli/stringer-preflight. Standard library only.

    python3 -m unittest discover -s tests -v

Every rule gets a true positive, a true negative and at least one false-positive trap,
spread over SwiftUI / Xcode, Expo, React Native and Flutter fixtures built in temp dirs.
"""
import importlib.machinery
import importlib.util
import io
import json
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
CLI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cli', 'stringer-preflight')
_loader = importlib.machinery.SourceFileLoader('stringer_preflight', CLI)
_spec = importlib.util.spec_from_loader('stringer_preflight', _loader)
pf = importlib.util.module_from_spec(_spec)
_loader.exec_module(pf)

CAMERA_TEXT = 'Scan receipts with the camera so you can file expenses faster.'
PHOTOS_TEXT = 'Choose a profile picture from your photo library.'
LOCATION_TEXT = 'Show coffee shops close to where you are right now.'
TRACKING_TEXT = 'Your identifier is used to measure which ads brought you here.'

# Fake credentials are assembled at runtime so that no secret-shaped literal lives in the repo.
FAKE_OPENAI = 'sk-' + 'proj-' + 'aB3dE6gH9jK2mN5pQ8sT1vW4yZ7cF0hL'
FAKE_ANTHROPIC = 'sk-' + 'ant-' + 'api03-qW3rT6yU9iO2pA5sD8fG1hJ4kL7zX0cV'
FAKE_STRIPE = 'sk_' + 'live_' + '4eC39HqLyjWDarjtT1zdp7dc'
FAKE_GITHUB = 'gh' + 'p_' + 'aB3dE6gH9jK2mN5pQ8sT1vW4yZ7cF0hL2xRt'
FAKE_SLACK = 'xo' + 'xb-' + '2048165134-9173650284716-aB3dE6gH9jK2mN5pQ8sT1vW4'


def plist(**keys):
    return plistlib.dumps(keys).decode('utf-8')


def clean_plist(**extra):
    base = {'CFBundleName': 'Demo', 'ITSAppUsesNonExemptEncryption': False, 'UILaunchScreen': {}}
    base.update(extra)
    return plist(**base)


def manifest(*categories, reasons=('CA92.1',)):
    return plist(NSPrivacyTracking=False, NSPrivacyAccessedAPITypes=[
        {'NSPrivacyAccessedAPIType': 'NSPrivacyAccessedAPICategory' + c,
         'NSPrivacyAccessedAPITypeReasons': list(reasons)} for c in categories])


def swift_app(files=None, **plist_extra):
    out = {
        'Demo.xcodeproj/project.pbxproj': '// !$*UTF8*$!\n{ objects = {}; }\n',
        'Demo/Info.plist': clean_plist(**plist_extra),
        'Demo/DemoApp.swift': 'import SwiftUI\n\n@main\nstruct DemoApp: App {\n'
                              '    var body: some Scene { WindowGroup { Text("Hello") } }\n}\n',
    }
    out.update(files or {})
    return out


def expo_app(files=None, info_plist=None, plugins=None, ios_extra=None, deps=None):
    ios = {'bundleIdentifier': 'app.demo', 'config': {'usesNonExemptEncryption': False},
           'infoPlist': info_plist or {}}
    ios.update(ios_extra or {})
    dependencies = {'expo': '~52.0.0', 'react': '18.3.1', 'react-native': '0.76.0'}
    dependencies.update(deps or {})
    out = {
        'package.json': json.dumps({'name': 'demo', 'dependencies': dependencies,
                                    'devDependencies': {'jest': '^29.0.0'}}, indent=2),
        'app.json': json.dumps({'expo': {'name': 'Demo', 'slug': 'demo', 'plugins': plugins or [], 'ios': ios}},
                               indent=2),
        'App.tsx': "import { Text } from 'react-native';\nexport default function App() {\n"
                   "  return <Text>Hello</Text>;\n}\n",
    }
    out.update(files or {})
    return out


def rn_app(files=None, deps=None, **plist_extra):
    dependencies = {'react': '18.3.1', 'react-native': '0.76.0'}
    dependencies.update(deps or {})
    plist_extra.setdefault('UILaunchStoryboardName', 'LaunchScreen')
    out = {
        'package.json': json.dumps({'name': 'demo', 'dependencies': dependencies}, indent=2),
        'app.json': json.dumps({'name': 'Demo', 'displayName': 'Demo'}),
        'ios/Demo/Info.plist': plist(CFBundleName='Demo', ITSAppUsesNonExemptEncryption=False, **plist_extra),
        'ios/Demo/AppDelegate.mm': '#import "AppDelegate.h"\n@implementation AppDelegate\n@end\n',
        'App.tsx': "import { Text } from 'react-native';\nexport default function App() {\n"
                   "  return <Text>Hello</Text>;\n}\n",
    }
    out.update(files or {})
    return out


def flutter_app(files=None, deps=(), **plist_extra):
    plist_extra.setdefault('UILaunchStoryboardName', 'LaunchScreen')
    pubspec = ('name: demo\nenvironment:\n  sdk: ^3.5.0\ndependencies:\n  flutter:\n    sdk: flutter\n' +
               ''.join('  %s: ^1.0.0\n' % d for d in deps) +
               'dev_dependencies:\n  flutter_test:\n    sdk: flutter\nflutter:\n  uses-material-design: true\n')
    out = {
        'pubspec.yaml': pubspec,
        'ios/Runner/Info.plist': plist(CFBundleName='Demo', ITSAppUsesNonExemptEncryption=False, **plist_extra),
        'lib/main.dart': "import 'package:flutter/material.dart';\n\nvoid main() => runApp(const MaterialApp());\n",
    }
    out.update(files or {})
    return out


class PreflightCase(unittest.TestCase):
    def project(self, files):
        root = tempfile.mkdtemp(prefix='pf-')
        self.addCleanup(shutil.rmtree, root, True)
        for rel, content in files.items():
            path = os.path.join(root, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            mode = 'wb' if isinstance(content, bytes) else 'w'
            with open(path, mode) as f:
                f.write(content)
        return root

    def scan(self, files, metadata=None):
        root = self.project(files)
        if metadata is not None and not os.path.isabs(metadata):
            metadata = os.path.join(root, metadata)
        return pf.scan(root, metadata)

    def flagged(self, report, rule_id, file=None, line=None):
        hits = [f for f in report.findings if f['rule_id'] == rule_id]
        self.assertTrue(hits, '%s expected, got %s' % (rule_id, report.rule_ids()))
        for f in hits:
            self.assertEqual(f['severity'], pf.RULES[rule_id][0])
            self.assertEqual(f['guideline'], pf.RULES[rule_id][1])
            self.assertTrue(f['file'])
            self.assertTrue(f['title'] and f['detail'] and f['fix'])
            self.assertIsInstance(f['line'], int)
            self.assertGreaterEqual(f['line'], 1)
        if file is not None:
            self.assertIn(file, [f['file'] for f in hits])
        if line is not None:
            self.assertIn(line, [f['line'] for f in hits if file is None or f['file'] == file])
        return hits

    def quiet(self, report, rule_id):
        hits = [f for f in report.findings if f['rule_id'] == rule_id]
        self.assertFalse(hits, '%s not expected: %s' % (rule_id, hits))

    def clear(self, report):
        self.assertEqual(report.findings, [], report.rule_ids())
        self.assertEqual(report.verdict(), 'CLEAR')
        self.assertEqual(report.verdict(strict=True), 'CLEAR')


# ----------------------------------------------------------------------------- baselines and stacks

class TestBaselines(PreflightCase):
    def test_clean_swiftui_app_is_clear(self):
        r = self.scan(swift_app())
        self.clear(r)
        self.assertEqual(r.stacks, ['swiftui'])

    def test_clean_uikit_app_is_ios_native(self):
        r = self.scan(swift_app({'Demo/DemoApp.swift': 'import UIKit\nclass AppDelegate: UIResponder {}\n'}))
        self.clear(r)
        self.assertEqual(r.stacks, ['ios-native'])

    def test_clean_expo_app_is_clear(self):
        r = self.scan(expo_app())
        self.clear(r)
        self.assertEqual(r.stacks, ['expo', 'react-native'])

    def test_clean_react_native_app_is_clear(self):
        r = self.scan(rn_app())
        self.clear(r)
        self.assertEqual(r.stacks, ['react-native'])

    def test_clean_flutter_app_is_clear(self):
        r = self.scan(flutter_app())
        self.clear(r)
        self.assertEqual(r.stacks, ['flutter'])

    def test_empty_directory_is_clear(self):
        r = self.scan({'README.md': 'nothing here\n'})
        self.clear(r)
        self.assertEqual(r.stacks, [])

    def test_fully_featured_compliant_swiftui_app_is_clear(self):
        r = self.scan(swift_app({
            'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults'),
            'Demo/Demo.entitlements': plist(**{'com.apple.developer.applesignin': ['Default']}),
            'Demo/Store.swift': '''import StoreKit
import AVFoundation
import GoogleSignIn

final class Store {
    let api = URL(string: "https://api.openai.com/v1/chat/completions")!
    let terms = URL(string: "https://demo.app/terms-of-service")!
    let privacy = URL(string: "https://demo.app/privacy-policy")!
    @AppStorage("aiConsent") var aiConsent = false

    func buy(_ product: Product) async throws { _ = try await product.purchase() }
    func restore() async throws { try await AppStore.sync() }
    func signUp(email: String) { Auth.auth().createUser(withEmail: email, password: "x") }
    func deleteAccount() async { }
    func google() { GIDSignIn.sharedInstance.signIn(withPresenting: vc) }
    func apple() -> some View { SignInWithAppleButton(.signIn) { _ in } onCompletion: { _ in } }
    func reportContent(id: String) { }
    func scan() { _ = AVCaptureDevice.default(for: .video) }
    var paywall: some View { SubscriptionStoreView(groupID: "1") }
}
''',
            'fastlane/metadata/en-US/name.txt': 'Demo Receipts\n',
            'fastlane/metadata/en-US/subtitle.txt': 'Expenses in seconds\n',
            'fastlane/metadata/en-US/keywords.txt': 'receipt,expense,scan\n',
            'fastlane/metadata/en-US/description.txt': 'Scan receipts and file expenses in seconds.\n',
            'fastlane/metadata/en-US/privacy_url.txt': 'https://demo.app/privacy\n',
            'fastlane/metadata/en-US/support_url.txt': 'https://demo.app/support\n',
            'fastlane/metadata/review_information/demo_user.txt': 'reviewer@demo.app\n',
            'fastlane/metadata/review_information/demo_password.txt': 'correct-horse\n',
        }, NSCameraUsageDescription=CAMERA_TEXT))
        self.clear(r)

    def test_fully_featured_compliant_expo_app_is_clear(self):
        r = self.scan(expo_app(
            {'App.tsx': '''import AsyncStorage from '@react-native-async-storage/async-storage';
import { CameraView } from 'expo-camera';
import * as Location from 'expo-location';
import Purchases from 'react-native-purchases';
import * as AppleAuthentication from 'expo-apple-authentication';
import { GoogleSignin } from '@react-native-google-signin/google-signin';

const API = __DEV__ ? 'http://localhost:3000' : 'https://api.demo.app';
export async function join(email, password) { return supabase.auth.signUp({ email, password }); }
export async function deleteAccount() { return fetch(API + '/delete-account', { method: 'POST' }); }
export async function restore() { return Purchases.restorePurchases(); }
export const links = { termsOfService: 'https://demo.app/terms', privacyPolicy: 'https://demo.app/privacy' };
''',
             '.stringers-preflight.json': json.dumps({'ignore_rules': ['IOS-META-002']})},
            info_plist={'NSCameraUsageDescription': CAMERA_TEXT},
            plugins=['expo-apple-authentication', ['expo-location', {'locationWhenInUsePermission': LOCATION_TEXT}]],
            ios_extra={'usesAppleSignIn': True, 'privacyManifests': {'NSPrivacyAccessedAPITypes': [
                {'NSPrivacyAccessedAPIType': 'NSPrivacyAccessedAPICategoryUserDefaults',
                 'NSPrivacyAccessedAPITypeReasons': ['CA92.1']}]}},
            deps={'expo-camera': '~16.0.0', 'expo-location': '~18.0.0', 'react-native-purchases': '^8.0.0',
                  '@react-native-async-storage/async-storage': '2.0.0'}))
        self.clear(r)
        self.assertEqual(r.suppressed, 1)

    def test_fully_featured_compliant_flutter_app_is_clear(self):
        r = self.scan(flutter_app(
            {'lib/main.dart': '''import 'package:flutter/foundation.dart';
import 'package:geolocator/geolocator.dart';
import 'package:in_app_purchase/in_app_purchase.dart';
import 'package:shared_preferences/shared_preferences.dart';

const apiBase = kDebugMode ? 'http://10.0.2.2:8080' : 'https://api.demo.app';
Future<void> restore() => InAppPurchase.instance.restorePurchases();
Future<Position> here() => Geolocator.getCurrentPosition();
''',
             'ios/Runner/PrivacyInfo.xcprivacy': manifest('UserDefaults')},
            deps=('geolocator', 'in_app_purchase', 'shared_preferences'),
            NSLocationWhenInUseUsageDescription=LOCATION_TEXT))
        self.clear(r)

    def test_binary_plist_is_parsed(self):
        files = swift_app({'Demo/Cam.swift': 'import AVFoundation\nlet d = AVCaptureDevice.default(for: .video)\n'})
        files['Demo/Info.plist'] = plistlib.dumps(
            {'ITSAppUsesNonExemptEncryption': False, 'UILaunchScreen': {}, 'NSCameraUsageDescription': CAMERA_TEXT},
            fmt=plistlib.FMT_BINARY)
        self.clear(self.scan(files))

    def test_corrupt_plist_and_json_do_not_crash(self):
        r = self.scan({'Demo/Info.plist': '<plist><dict><key>broken', 'package.json': '{not json',
                       'app.json': '[1, 2', 'Demo/A.swift': 'import SwiftUI\n'})
        self.assertEqual(r.verdict(), 'CLEAR')

    def test_expo_dynamic_config_is_understood(self):
        files = expo_app({'App.tsx': "import { CameraView } from 'expo-camera';\n",
                          'app.config.ts': "export default { expo: { ios: { config: { usesNonExemptEncryption: false },\n"
                                           "  infoPlist: { NSCameraUsageDescription: 'Scan receipts with the camera.' } } } };\n"})
        del files['app.json']
        self.clear(self.scan(files))


# ----------------------------------------------------------------------------- privacy manifest, tracking

class TestPrivacyManifest(PreflightCase):
    def test_priv001_swift_userdefaults_without_manifest(self):
        r = self.scan(swift_app({'Demo/Settings.swift': 'import Foundation\n\nlet seen = UserDefaults.standard.bool(forKey: "seen")\n'}))
        hits = self.flagged(r, 'IOS-PRIV-001', file='Demo/Settings.swift', line=3)
        self.assertIn('NSPrivacyAccessedAPICategoryUserDefaults', hits[0]['detail'])
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_priv001_expo_asyncstorage_without_manifest(self):
        r = self.scan(expo_app({'App.tsx': "import AsyncStorage from '@react-native-async-storage/async-storage';\n"
                                           "AsyncStorage.setItem('k', 'v');\n"}))
        self.flagged(r, 'IOS-PRIV-001', file='App.tsx', line=1)

    def test_priv001_flutter_shared_preferences_without_manifest(self):
        r = self.scan(flutter_app({'lib/prefs.dart': "import 'package:shared_preferences/shared_preferences.dart';\n"},
                                  deps=('shared_preferences',)))
        self.flagged(r, 'IOS-PRIV-001')

    def test_priv001_react_native_dependency_only(self):
        r = self.scan(rn_app(deps={'@react-native-async-storage/async-storage': '2.0.0'}))
        self.flagged(r, 'IOS-PRIV-001', file='package.json')

    def test_priv001_lists_every_category(self):
        r = self.scan(swift_app({'Demo/Sys.swift': 'let up = ProcessInfo.processInfo.systemUptime\n'
                                                   'let free = try url.resourceValues(forKeys: [.volumeAvailableCapacityKey])\n'
                                                   'let kb = UITextInputMode.activeInputModes\n'
                                                   'let d = attrs[.modificationDate] ?? attrs.fileModificationDate()\n'}))
        detail = self.flagged(r, 'IOS-PRIV-001')[0]['detail']
        for cat in ('SystemBootTime', 'DiskSpace', 'ActiveKeyboards', 'FileTimestamp'):
            self.assertIn('NSPrivacyAccessedAPICategory' + cat, detail)

    def test_priv001_tn_manifest_present(self):
        r = self.scan(swift_app({'Demo/Settings.swift': 'let v = UserDefaults.standard\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults')}))
        self.clear(r)

    def test_priv001_tn_expo_privacy_manifests(self):
        r = self.scan(expo_app({'App.tsx': "import AsyncStorage from '@react-native-async-storage/async-storage';\n"},
                               ios_extra={'privacyManifests': {'NSPrivacyAccessedAPITypes': [
                                   {'NSPrivacyAccessedAPIType': 'NSPrivacyAccessedAPICategoryUserDefaults',
                                    'NSPrivacyAccessedAPITypeReasons': ['CA92.1']}]}}))
        self.clear(r)

    def test_priv001_trap_comment_debug_tests_and_pods(self):
        r = self.scan(swift_app({
            'Demo/Notes.swift': '// UserDefaults.standard would be the old way\n/* NSUserDefaults too */\n'
                                '#if DEBUG\nlet dbg = UserDefaults.standard\n#endif\n',
            'DemoTests/SettingsTests.swift': 'let v = UserDefaults.standard\n',
            'Pods/SDK/Store.swift': 'let v = UserDefaults.standard\n',
            'Pods/SDK/PrivacyInfo.xcprivacy': manifest('DiskSpace'),
        }))
        self.clear(r)

    def test_priv001_trap_stat_call_in_javascript_is_not_c_stat(self):
        r = self.scan(expo_app({'App.tsx': "const info = await fs.stat(path);\nconst s = stat(path);\n"}))
        self.quiet(r, 'IOS-PRIV-001')

    def test_priv001_c_stat_in_objc_counts(self):
        r = self.scan(swift_app({'Demo/File.m': '#include <sys/stat.h>\nint age(const char *p) { struct stat s; return stat(p, &s); }\n'}))
        self.assertIn('FileTimestamp', self.flagged(r, 'IOS-PRIV-001', file='Demo/File.m', line=2)[0]['detail'])

    def test_priv002_manifest_misses_a_category(self):
        r = self.scan(swift_app({'Demo/Sys.swift': 'let a = UserDefaults.standard\nlet up = ProcessInfo.processInfo.systemUptime\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults')}))
        hits = self.flagged(r, 'IOS-PRIV-002', file='Demo/Sys.swift', line=2)
        self.assertEqual(len(hits), 1)
        self.assertIn('SystemBootTime', hits[0]['detail'])
        self.quiet(r, 'IOS-PRIV-001')

    def test_priv002_empty_reasons_array(self):
        r = self.scan(swift_app({'Demo/S.swift': 'let a = UserDefaults.standard\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults', reasons=())}))
        self.flagged(r, 'IOS-PRIV-002', file='Demo/PrivacyInfo.xcprivacy')

    def test_priv002_expo_manifest_misses_category(self):
        r = self.scan(expo_app({'App.tsx': "import AsyncStorage from '@react-native-async-storage/async-storage';\n"},
                               ios_extra={'privacyManifests': {'NSPrivacyAccessedAPITypes': [
                                   {'NSPrivacyAccessedAPIType': 'NSPrivacyAccessedAPICategoryDiskSpace',
                                    'NSPrivacyAccessedAPITypeReasons': ['E174.1']}]}}))
        self.flagged(r, 'IOS-PRIV-002', file='App.tsx')

    def test_priv002_flutter_manifest_without_api_types(self):
        r = self.scan(flutter_app({'lib/p.dart': "import 'package:shared_preferences/shared_preferences.dart';\n",
                                   'ios/Runner/PrivacyInfo.xcprivacy': plist(NSPrivacyTracking=False)}))
        self.flagged(r, 'IOS-PRIV-002', file='lib/p.dart')

    def test_priv002_tn_all_categories_declared(self):
        r = self.scan(swift_app({'Demo/Sys.swift': 'let a = UserDefaults.standard\nlet up = ProcessInfo.processInfo.systemUptime\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults', 'SystemBootTime')}))
        self.clear(r)

    def test_priv002_trap_usage_only_in_preview(self):
        r = self.scan(swift_app({'Demo/V.swift': 'import SwiftUI\nstruct V: View { var body: some View { Text("x") } }\n'
                                                 '#Preview {\n    let _ = ProcessInfo.processInfo.systemUptime\n    return V()\n}\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults')}))
        self.clear(r)

    def test_priv003_swift_sdk_without_att(self):
        r = self.scan(swift_app({'Demo/Ads.swift': 'import GoogleMobileAds\n\nfunc start() { GADMobileAds.sharedInstance().start() }\n'}))
        hits = self.flagged(r, 'IOS-PRIV-003', file='Demo/Ads.swift', line=1)
        self.assertIn('NSUserTrackingUsageDescription', hits[0]['detail'])
        self.assertIn('requestTrackingAuthorization', hits[0]['detail'])
        self.assertEqual(r.verdict(), 'HIGH')

    def test_priv003_description_present_but_no_prompt(self):
        r = self.scan(swift_app({'Demo/Ads.swift': 'import AppsFlyerLib\n'}, NSUserTrackingUsageDescription=TRACKING_TEXT))
        detail = self.flagged(r, 'IOS-PRIV-003')[0]['detail']
        self.assertNotIn('NSUserTrackingUsageDescription', detail)

    def test_priv003_react_native_dependency(self):
        r = self.scan(rn_app(deps={'react-native-appsflyer': '^6.0.0'}))
        self.flagged(r, 'IOS-PRIV-003', file='package.json')

    def test_priv003_flutter_dependency(self):
        r = self.scan(flutter_app(deps=('google_mobile_ads',)))
        self.flagged(r, 'IOS-PRIV-003', file='pubspec.yaml')

    def test_priv003_tn_swift_with_att(self):
        r = self.scan(swift_app({'Demo/Ads.swift': 'import GoogleMobileAds\nimport AppTrackingTransparency\n'
                                                   'func ask() { ATTrackingManager.requestTrackingAuthorization { _ in } }\n'},
                                NSUserTrackingUsageDescription=TRACKING_TEXT))
        self.clear(r)

    def test_priv003_tn_expo_with_tracking_plugin(self):
        r = self.scan(expo_app({'App.tsx': "import mobileAds from 'react-native-google-mobile-ads';\n"
                                           "import { requestTrackingPermissionsAsync } from 'expo-tracking-transparency';\n"},
                               plugins=['expo-tracking-transparency']))
        self.clear(r)

    def test_priv003_trap_word_adjust_and_branch_in_plain_code(self):
        r = self.scan(swift_app({'Demo/Layout.swift': 'func adjustLayout() { let branch = "main"; let Adjust = 1 }\n'
                                                      '// AppsFlyer was removed in 2.0\n'}))
        self.clear(r)

    def test_priv003_trap_dev_dependency_and_node_modules(self):
        files = rn_app({'node_modules/react-native-appsflyer/index.js': "export const AppsFlyer = {};\n"})
        files['package.json'] = json.dumps({'dependencies': {'react-native': '0.76.0'},
                                            'devDependencies': {'react-native-appsflyer': '^6.0.0'}}, indent=2)
        self.clear(self.scan(files))


# ----------------------------------------------------------------------------- permissions

class TestPermissions(PreflightCase):
    def test_plist001_swift_camera(self):
        r = self.scan(swift_app({'Demo/Cam.swift': 'import AVFoundation\n\nlet device = AVCaptureDevice.default(for: .video)\n'}))
        self.flagged(r, 'IOS-PLIST-001', file='Demo/Cam.swift', line=3)
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_plist001_image_picker_with_camera_source(self):
        r = self.scan(swift_app({'Demo/Pick.swift': 'let p = UIImagePickerController()\np.sourceType = .camera\n'}))
        self.flagged(r, 'IOS-PLIST-001', file='Demo/Pick.swift', line=1)

    def test_plist001_expo_camera(self):
        r = self.scan(expo_app({'App.tsx': "import { CameraView } from 'expo-camera';\n"}))
        self.flagged(r, 'IOS-PLIST-001', file='App.tsx', line=1)

    def test_plist001_react_native_vision_camera(self):
        r = self.scan(rn_app({'src/Scan.tsx': "import { Camera } from 'react-native-vision-camera';\n"}))
        self.flagged(r, 'IOS-PLIST-001', file='src/Scan.tsx')

    def test_plist001_flutter_image_source_camera(self):
        r = self.scan(flutter_app({'lib/pick.dart': "final f = await picker.pickImage(source: ImageSource.camera);\n"}))
        self.flagged(r, 'IOS-PLIST-001', file='lib/pick.dart')

    def test_plist001_tn_swift_plist_key(self):
        r = self.scan(swift_app({'Demo/Cam.swift': 'let d = AVCaptureDevice.default(for: .video)\n'},
                                NSCameraUsageDescription=CAMERA_TEXT))
        self.clear(r)

    def test_plist001_tn_xcode_build_setting_key(self):
        files = swift_app({'Demo/Cam.swift': 'let d = AVCaptureDevice.default(for: .video)\n'})
        del files['Demo/Info.plist']
        files['Demo.xcodeproj/project.pbxproj'] = (
            '// !$*UTF8*$!\nbuildSettings = {\n  GENERATE_INFOPLIST_FILE = YES;\n'
            '  INFOPLIST_KEY_NSCameraUsageDescription = "%s";\n'
            '  INFOPLIST_KEY_ITSAppUsesNonExemptEncryption = NO;\n'
            '  INFOPLIST_KEY_UILaunchScreen_Generation = YES;\n};\n' % CAMERA_TEXT)
        self.clear(self.scan(files))

    def test_plist001_tn_expo_info_plist(self):
        r = self.scan(expo_app({'App.tsx': "import { CameraView } from 'expo-camera';\n"},
                               info_plist={'NSCameraUsageDescription': CAMERA_TEXT}))
        self.clear(r)

    def test_plist001_tn_expo_config_plugin(self):
        r = self.scan(expo_app({'App.tsx': "import { CameraView } from 'expo-camera';\n"},
                               plugins=[['expo-camera', {'cameraPermission': CAMERA_TEXT}]]))
        self.clear(r)

    def test_plist001_tn_react_native_and_flutter(self):
        self.clear(self.scan(rn_app({'src/Scan.tsx': "import { Camera } from 'react-native-vision-camera';\n"},
                                    NSCameraUsageDescription=CAMERA_TEXT)))
        self.clear(self.scan(flutter_app({'lib/pick.dart': "picker.pickImage(source: ImageSource.camera);\n"},
                                         NSCameraUsageDescription=CAMERA_TEXT)))

    def test_plist001_trap_picker_for_library_only(self):
        r = self.scan(swift_app({'Demo/Pick.swift': 'let p = UIImagePickerController()\np.sourceType = .photoLibrary\n'}))
        self.clear(r)

    def test_plist001_trap_comments_debug_preview_tests(self):
        r = self.scan(swift_app({
            'Demo/A.swift': '// AVCaptureDevice.default(for: .video)\n/*\n AVCaptureSession()\n*/\n'
                            '#if DEBUG\nlet d = AVCaptureDevice.default(for: .video)\n#endif\n'
                            '#Preview {\n    CameraPreview(device: AVCaptureDevice.default(for: .video))\n}\n',
            'DemoUITests/CamUITests.swift': 'let d = AVCaptureDevice.default(for: .video)\n',
            'Demo/Tests/Helper.swift': 'let d = AVCaptureDevice.default(for: .video)\n',
            'Demo/CameraTests.swift': 'let d = AVCaptureDevice.default(for: .video)\n',
        }))
        self.clear(r)

    def test_plist001_trap_test_target_plist_does_not_satisfy(self):
        r = self.scan(swift_app({'Demo/Cam.swift': 'let d = AVCaptureDevice.default(for: .video)\n',
                                 'DemoTests/Info.plist': plist(NSCameraUsageDescription=CAMERA_TEXT),
                                 'Pods/X/Info.plist': plist(NSCameraUsageDescription=CAMERA_TEXT)}))
        self.flagged(r, 'IOS-PLIST-001')

    def test_plist001_trap_js_tests_and_mocks(self):
        r = self.scan(expo_app({'__tests__/cam.test.tsx': "import { CameraView } from 'expo-camera';\n",
                                'src/cam.spec.ts': "import { CameraView } from 'expo-camera';\n",
                                '__mocks__/expo-camera.ts': "export const CameraView = 'expo-camera';\n",
                                'node_modules/expo-camera/index.js': "module.exports = 'expo-camera';\n"}))
        self.clear(r)

    def test_plist002_swift_photo_library(self):
        r = self.scan(swift_app({'Demo/Save.swift': 'import Photos\n\nPHPhotoLibrary.requestAuthorization { _ in }\n'}))
        self.flagged(r, 'IOS-PLIST-002', file='Demo/Save.swift', line=3)

    def test_plist002_objc_save_to_album(self):
        r = self.scan(swift_app({'Demo/Save.m': 'void save(UIImage *i) { UIImageWriteToSavedPhotosAlbum(i, nil, nil, nil); }\n'}))
        self.flagged(r, 'IOS-PLIST-002', file='Demo/Save.m', line=1)

    def test_plist002_expo_media_library(self):
        r = self.scan(expo_app({'App.tsx': "import * as MediaLibrary from 'expo-media-library';\n"}))
        self.flagged(r, 'IOS-PLIST-002', file='App.tsx')

    def test_plist002_tn_either_key(self):
        code = {'Demo/Save.swift': 'PHPhotoLibrary.requestAuthorization { _ in }\n'}
        self.clear(self.scan(swift_app(code, NSPhotoLibraryUsageDescription=PHOTOS_TEXT)))
        self.clear(self.scan(swift_app(code, NSPhotoLibraryAddUsageDescription='Save edited receipts to your photo library.')))

    def test_plist002_tn_expo_plugin(self):
        r = self.scan(expo_app({'App.tsx': "import * as MediaLibrary from 'expo-media-library';\n"},
                               plugins=['expo-media-library']))
        self.clear(r)

    def test_plist002_trap_phpicker_needs_no_permission(self):
        r = self.scan(swift_app({'Demo/Pick.swift': 'import PhotosUI\n\nvar config = PHPickerConfiguration(photoLibrary: PHPhotoLibrary.shared())\n'
                                                    'let picker = PHPickerViewController(configuration: config)\n'
                                                    'struct P: View { var body: some View { PhotosPicker("Pick", selection: $item) } }\n'}))
        self.clear(r)

    def test_plist002_trap_comment_only(self):
        r = self.scan(swift_app({'Demo/Pick.swift': '// PHPhotoLibrary.requestAuthorization is not needed any more\n'}))
        self.clear(r)

    def test_plist003_swift_location(self):
        r = self.scan(swift_app({'Demo/Loc.swift': 'import CoreLocation\nlet m = CLLocationManager()\n'}))
        self.flagged(r, 'IOS-PLIST-003', file='Demo/Loc.swift', line=2)

    def test_plist003_expo_location(self):
        r = self.scan(expo_app({'App.tsx': "import * as Location from 'expo-location';\n"}))
        self.flagged(r, 'IOS-PLIST-003', file='App.tsx')

    def test_plist003_flutter_geolocator(self):
        r = self.scan(flutter_app({'lib/loc.dart': "import 'package:geolocator/geolocator.dart';\n"}, deps=('geolocator',)))
        self.flagged(r, 'IOS-PLIST-003', file='lib/loc.dart')

    def test_plist003_flutter_dependency_only(self):
        r = self.scan(flutter_app(deps=('geolocator',)))
        self.flagged(r, 'IOS-PLIST-003', file='pubspec.yaml', line=7)

    def test_plist003_tn_all_stacks(self):
        self.clear(self.scan(swift_app({'Demo/Loc.swift': 'let m = CLLocationManager()\n'},
                                       NSLocationWhenInUseUsageDescription=LOCATION_TEXT)))
        self.clear(self.scan(expo_app({'App.tsx': "import * as Location from 'expo-location';\n"},
                                      info_plist={'NSLocationWhenInUseUsageDescription': LOCATION_TEXT})))
        self.clear(self.scan(flutter_app(deps=('geolocator',), NSLocationWhenInUseUsageDescription=LOCATION_TEXT)))

    def test_plist003_trap_flutter_dev_dependency_and_comment(self):
        files = flutter_app({'lib/loc.dart': "// import 'package:geolocator/geolocator.dart';\n",
                             'test/loc_test.dart': "import 'package:geolocator/geolocator.dart';\n",
                             'integration_test/app_test.dart': "import 'package:geolocator/geolocator.dart';\n"})
        files['pubspec.yaml'] = files['pubspec.yaml'].replace('dev_dependencies:\n', 'dev_dependencies:\n  geolocator: ^1.0.0\n')
        files['pubspec.yaml'] = files['pubspec.yaml'].replace('dependencies:\n', 'dependencies:\n  # geolocator: ^1.0.0\n', 1)
        self.clear(self.scan(files))

    def test_plist004_each_protected_resource(self):
        cases = [
            ('AVAudioRecorder(url: u, settings: [:])', 'NSMicrophoneUsageDescription'),
            ('SFSpeechRecognizer()', 'NSSpeechRecognitionUsageDescription'),
            ('CNContactStore()', 'NSContactsUsageDescription'),
            ('CBCentralManager(delegate: nil, queue: nil)', 'NSBluetoothAlwaysUsageDescription'),
            ('LAContext()', 'NSFaceIDUsageDescription'),
            ('HKHealthStore()', 'NSHealthShareUsageDescription'),
            ('EKEventStore()', 'NSCalendarsFullAccessUsageDescription'),
        ]
        for code, key in cases:
            with self.subTest(api=code):
                files = {'Demo/Use.swift': 'import Foundation\nlet x = %s\n' % code}
                r = self.scan(swift_app(files))
                hits = self.flagged(r, 'IOS-PLIST-004', file='Demo/Use.swift', line=2)
                self.assertEqual(len(hits), 1)
                self.assertEqual(r.verdict(), 'HIGH')
                self.clear(self.scan(swift_app(files, **{key: 'Needed so the core feature of this app can work for you.'})))

    def test_plist004_expo_contacts_and_face_id(self):
        r = self.scan(expo_app({'App.tsx': "import * as Contacts from 'expo-contacts';\n"
                                           "import * as LocalAuthentication from 'expo-local-authentication';\n"}))
        self.assertEqual(len(self.flagged(r, 'IOS-PLIST-004', file='App.tsx')), 2)

    def test_plist004_tn_expo_plugins(self):
        r = self.scan(expo_app({'App.tsx': "import * as Contacts from 'expo-contacts';\n"
                                           "import * as LocalAuthentication from 'expo-local-authentication';\n"},
                               plugins=['expo-contacts', ['expo-local-authentication', {'faceIDPermission': 'Unlock with Face ID.'}]]))
        self.clear(r)

    def test_plist004_trap_debug_block_and_tests(self):
        r = self.scan(swift_app({'Demo/Bio.swift': '#if DEBUG\nlet c = LAContext()\n#endif\n// CNContactStore()\n',
                                 'DemoTests/BioTests.swift': 'let c = LAContext()\n'}))
        self.clear(r)

    def test_plist005_empty_placeholder_and_short(self):
        r = self.scan(swift_app(NSCameraUsageDescription='', NSMicrophoneUsageDescription='TODO: write this',
                                NSContactsUsageDescription='test', NSFaceIDUsageDescription='Face ID'))
        hits = self.flagged(r, 'IOS-PLIST-005', file='Demo/Info.plist')
        self.assertEqual(len(hits), 4)
        self.assertTrue(all(h['line'] > 1 for h in hits))
        self.assertEqual(r.verdict(), 'HIGH')

    def test_plist005_expo_info_plist(self):
        r = self.scan(expo_app(info_plist={'NSCameraUsageDescription': 'Camera'}))
        self.flagged(r, 'IOS-PLIST-005', file='app.json')

    def test_plist005_xcode_build_setting(self):
        files = swift_app()
        files['Demo.xcodeproj/project.pbxproj'] = 'INFOPLIST_KEY_NSCameraUsageDescription = "TBD";\n'
        self.flagged(self.scan(files), 'IOS-PLIST-005', file='Demo.xcodeproj/project.pbxproj', line=1)

    def test_plist005_flutter_plist(self):
        r = self.scan(flutter_app(NSLocationWhenInUseUsageDescription='location'))
        self.flagged(r, 'IOS-PLIST-005', file='ios/Runner/Info.plist')

    def test_plist005_tn_good_descriptions(self):
        r = self.scan(swift_app(NSCameraUsageDescription=CAMERA_TEXT, NSPhotoLibraryUsageDescription=PHOTOS_TEXT,
                                NSLocationWhenInUseUsageDescription='$(PRODUCT_NAME) shows nearby stores on the map.'))
        self.clear(r)

    def test_plist005_trap_word_test_inside_real_sentence_and_other_keys(self):
        r = self.scan(swift_app(NSCameraUsageDescription='Scan your lab test results with the camera.',
                                CFBundleDisplayName='Test', NSHumanReadableCopyright='TODO'))
        self.clear(r)

    def test_plist006_missing_in_native_plist(self):
        files = swift_app()
        files['Demo/Info.plist'] = plist(CFBundleName='Demo', UILaunchScreen={})
        r = self.scan(files)
        self.flagged(r, 'IOS-PLIST-006', file='Demo/Info.plist', line=1)
        self.assertEqual(r.verdict(), 'HIGH')
        self.assertEqual(r.verdict(strict=True), 'BLOCKED')

    def test_plist006_missing_in_expo(self):
        files = expo_app()
        files['app.json'] = json.dumps({'expo': {'name': 'Demo', 'slug': 'demo', 'ios': {}}})
        self.flagged(self.scan(files), 'IOS-PLIST-006', file='app.json')

    def test_plist006_missing_in_flutter(self):
        files = flutter_app()
        files['ios/Runner/Info.plist'] = plist(CFBundleName='Demo', UILaunchStoryboardName='LaunchScreen')
        self.flagged(self.scan(files), 'IOS-PLIST-006', file='ios/Runner/Info.plist')

    def test_plist006_tn_expo_info_plist_key(self):
        files = expo_app()
        files['app.json'] = json.dumps({'expo': {'name': 'Demo', 'ios': {'infoPlist': {'ITSAppUsesNonExemptEncryption': False}}}})
        self.clear(self.scan(files))

    def test_plist006_tn_value_true_is_still_declared(self):
        self.clear(self.scan(swift_app(ITSAppUsesNonExemptEncryption=True)))

    def test_plist006_trap_extension_test_and_pod_plists_are_not_app_plists(self):
        r = self.scan(swift_app({
            'Widget/Info.plist': plist(NSExtension={'NSExtensionPointIdentifier': 'com.apple.widgetkit-extension'}),
            'DemoTests/Info.plist': plist(CFBundleName='DemoTests'),
            'DemoUITests/Info.plist': plist(CFBundleName='DemoUITests'),
            'Pods/SDK/Info.plist': plist(CFBundleName='SDK'),
            'Vendor.framework/Info.plist': plist(CFBundleName='Vendor'),
        }))
        self.clear(r)

    def test_plist006_trap_no_ios_config_at_all(self):
        self.clear(self.scan({'Sources/Lib/Lib.swift': 'public struct Lib {}\n', 'Package.swift': '// swift-tools-version:5.9\n'}))

    def test_plist007_arbitrary_loads_native(self):
        r = self.scan(swift_app(NSAppTransportSecurity={'NSAllowsArbitraryLoads': True}))
        hits = self.flagged(r, 'IOS-PLIST-007', file='Demo/Info.plist')
        self.assertGreater(hits[0]['line'], 1)

    def test_plist007_arbitrary_loads_expo(self):
        r = self.scan(expo_app(info_plist={'NSAppTransportSecurity': {'NSAllowsArbitraryLoads': True}}))
        self.flagged(r, 'IOS-PLIST-007', file='app.json')

    def test_plist007_arbitrary_loads_react_native(self):
        r = self.scan(rn_app(NSAppTransportSecurity={'NSAllowsArbitraryLoads': True}))
        self.flagged(r, 'IOS-PLIST-007', file='ios/Demo/Info.plist')

    def test_plist007_tn_false_or_absent(self):
        self.clear(self.scan(swift_app(NSAppTransportSecurity={'NSAllowsArbitraryLoads': False})))
        self.clear(self.scan(swift_app()))

    def test_plist007_trap_scoped_exception_domains(self):
        r = self.scan(rn_app(NSAppTransportSecurity={
            'NSAllowsLocalNetworking': True,
            'NSExceptionDomains': {'localhost': {'NSExceptionAllowsInsecureHTTPLoads': True}}}))
        self.clear(r)

    def test_plist007_trap_multiline_xml_plist(self):
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
               '<plist version="1.0">\n<dict>\n  <key>ITSAppUsesNonExemptEncryption</key>\n  <false/>\n'
               '  <key>UILaunchScreen</key>\n  <dict/>\n  <key>NSAppTransportSecurity</key>\n  <dict>\n'
               '    <key>NSAllowsArbitraryLoads</key>\n\n    <!-- NSAllowsArbitraryLoads true was removed -->\n    <false/>\n'
               '  </dict>\n</dict>\n</plist>\n')
        files = swift_app()
        files['Demo/Info.plist'] = xml
        self.clear(self.scan(files))

    def test_plist008_uiwebview_in_swift(self):
        r = self.scan(swift_app({'Demo/Web.swift': 'import UIKit\n\nlet web = UIWebView(frame: .zero)\n'}))
        self.flagged(r, 'IOS-PLIST-008', file='Demo/Web.swift', line=3)
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_plist008_uiwebview_in_objc_header(self):
        r = self.scan(rn_app({'ios/Demo/Legacy.h': '@interface Legacy : UIViewController\n@property UIWebView *web;\n@end\n'}))
        self.flagged(r, 'IOS-PLIST-008', file='ios/Demo/Legacy.h', line=2)

    def test_plist008_uiwebview_in_storyboard(self):
        r = self.scan(swift_app({'Demo/Main.storyboard': '<document>\n<scene>\n<webView contentMode="scaleToFill" id="abc"/>\n</scene>\n</document>\n'}))
        self.flagged(r, 'IOS-PLIST-008', file='Demo/Main.storyboard', line=3)

    def test_plist008_tn_wkwebview(self):
        r = self.scan(swift_app({'Demo/Web.swift': 'import WebKit\nlet web = WKWebView(frame: .zero)\n',
                                 'Demo/Main.storyboard': '<document><wkWebView id="abc"/></document>\n'}))
        self.clear(r)

    def test_plist008_trap_comment_identifier_and_pods(self):
        r = self.scan(swift_app({'Demo/Web.swift': '// UIWebView was replaced in 3.0\nlet MyUIWebViewLike = 1\n/* UIWebView */\n',
                                 'Pods/Old/Web.m': 'UIWebView *w;\n',
                                 'Carthage/Checkouts/Old/Web.swift': 'let w = UIWebView()\n'}))
        self.clear(r)

    def test_plist009_no_launch_screen(self):
        files = swift_app()
        files['Demo/Info.plist'] = plist(CFBundleName='Demo', ITSAppUsesNonExemptEncryption=False)
        r = self.scan(files)
        self.flagged(r, 'IOS-PLIST-009', file='Demo/Info.plist')
        self.assertEqual(r.verdict(), 'WARN')
        self.assertEqual(r.verdict(strict=True), 'WARN')

    def test_plist009_tn_storyboard_or_generated(self):
        files = swift_app()
        files['Demo/Info.plist'] = plist(ITSAppUsesNonExemptEncryption=False, UILaunchStoryboardName='Launch')
        self.clear(self.scan(files))
        files['Demo/Info.plist'] = plist(ITSAppUsesNonExemptEncryption=False)
        files['Demo.xcodeproj/project.pbxproj'] = 'INFOPLIST_KEY_UILaunchScreen_Generation = YES;\n'
        self.clear(self.scan(files))

    def test_plist009_trap_expo_managed_and_extension(self):
        self.quiet(self.scan(expo_app()), 'IOS-PLIST-009')
        r = self.scan(swift_app({'Share/Info.plist': plist(NSExtension={'NSExtensionPointIdentifier': 'com.apple.share-services'})}))
        self.clear(r)


# ----------------------------------------------------------------------------- accounts, login, AI

class TestAccountsAndAI(PreflightCase):
    IGNORE_DEMO = {'.stringers-preflight.json': json.dumps({'ignore_rules': ['IOS-META-002']})}

    def test_auth001_swift_google_sign_in(self):
        r = self.scan(swift_app({'Demo/Login.swift': 'import GoogleSignIn\n\nfunc go() { GIDSignIn.sharedInstance.signIn(withPresenting: vc) }\n'}))
        self.flagged(r, 'IOS-AUTH-001', file='Demo/Login.swift', line=1)
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_auth001_react_native_google_and_facebook(self):
        r = self.scan(rn_app({'src/auth.ts': "import { GoogleSignin } from '@react-native-google-signin/google-signin';\n"
                                             "import { LoginManager } from 'react-native-fbsdk-next';\n"}))
        self.flagged(r, 'IOS-AUTH-001', file='src/auth.ts', line=1)

    def test_auth001_flutter_google_sign_in(self):
        r = self.scan(flutter_app({'lib/auth.dart': "import 'package:google_sign_in/google_sign_in.dart';\n"}, deps=('google_sign_in',)))
        self.flagged(r, 'IOS-AUTH-001', file='lib/auth.dart')

    def test_auth001_other_providers(self):
        for sdk in ('FBSDKLoginKit', 'KakaoSDKAuth', 'NaverThirdPartyLogin', 'LineSDK'):
            with self.subTest(sdk=sdk):
                self.flagged(self.scan(swift_app({'Demo/L.swift': 'import %s\n' % sdk})), 'IOS-AUTH-001', line=1)

    def test_auth001_tn_swift_sign_in_with_apple(self):
        files = dict(self.IGNORE_DEMO)
        files.update({'Demo/Login.swift': 'import GoogleSignIn\nimport AuthenticationServices\n'
                                          'let p = ASAuthorizationAppleIDProvider()\n'})
        self.clear(self.scan(swift_app(files)))

    def test_auth001_tn_expo_apple_authentication(self):
        r = self.scan(expo_app({'App.tsx': "import { GoogleSignin } from '@react-native-google-signin/google-signin';\n"
                                           "import * as AppleAuthentication from 'expo-apple-authentication';\n"}))
        self.quiet(r, 'IOS-AUTH-001')

    def test_auth001_tn_flutter_sign_in_with_apple(self):
        r = self.scan(flutter_app(deps=('google_sign_in', 'sign_in_with_apple')))
        self.quiet(r, 'IOS-AUTH-001')

    def test_auth001_tn_entitlement_counts(self):
        r = self.scan(swift_app({'Demo/L.swift': 'import GoogleSignIn\n',
                                 'Demo/Demo.entitlements': plist(**{'com.apple.developer.applesignin': ['Default']})}))
        self.quiet(r, 'IOS-AUTH-001')

    def test_auth001_trap_apple_login_only_in_tests_does_not_count(self):
        r = self.scan(swift_app({'Demo/L.swift': 'import GoogleSignIn\n',
                                 'DemoTests/AppleTests.swift': 'let p = ASAuthorizationAppleIDProvider()\n'}))
        self.flagged(r, 'IOS-AUTH-001')

    def test_auth001_trap_comment_and_google_maps(self):
        r = self.scan(swift_app({'Demo/Map.swift': 'import GoogleMaps\n// import GoogleSignIn\nlet GoogleSignInDisabled = true\n'}))
        self.clear(r)

    def test_auth002_swift_firebase_create_user(self):
        r = self.scan(swift_app({'Demo/Auth.swift': 'func join() {\n    Auth.auth().createUser(withEmail: e, password: p)\n}\n'}))
        self.flagged(r, 'IOS-AUTH-002', file='Demo/Auth.swift', line=2)
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_auth002_expo_supabase_sign_up(self):
        r = self.scan(expo_app({'App.tsx': "export const join = (email, password) => supabase.auth.signUp({ email, password });\n"}))
        self.flagged(r, 'IOS-AUTH-002', file='App.tsx', line=1)

    def test_auth002_flutter_firebase(self):
        r = self.scan(flutter_app({'lib/auth.dart': "Future<void> join() => auth.createUserWithEmailAndPassword(email: e, password: p);\n"}))
        self.flagged(r, 'IOS-AUTH-002', file='lib/auth.dart')

    def test_auth002_tn_deletion_variants(self):
        variants = ['func deleteAccount() {}', 'try await user.delete()', 'let path = "/delete-account"',
                    'struct AccountDeletionView {}', 'supabase.auth.admin.deleteUser(id)', 'func deactivateAccount() {}']
        for v in variants:
            with self.subTest(deletion=v):
                r = self.scan(swift_app({'Demo/Auth.swift': 'func join() { Auth.auth().createUser(withEmail: e, password: p) }\n' + v + '\n'}))
                self.quiet(r, 'IOS-AUTH-002')

    def test_auth002_tn_deletion_in_another_file(self):
        r = self.scan(rn_app({'src/join.ts': "export const join = () => api.signUp(form);\n",
                              'src/settings/Danger.tsx': "export const remove = () => api.post('/delete-account');\n"}))
        self.quiet(r, 'IOS-AUTH-002')

    def test_auth002_trap_deletion_only_in_comment_or_server(self):
        r = self.scan(rn_app({'src/join.ts': "// TODO deleteAccount\nexport const join = () => api.signUp(form);\n",
                              'server/routes.ts': "app.post('/delete-account', handler);\n"}))
        self.flagged(r, 'IOS-AUTH-002', file='src/join.ts', line=2)

    def test_auth002_trap_signup_in_comment_string_free_code(self):
        r = self.scan(swift_app({'Demo/A.swift': '// signUp(email) is handled on the web\nlet signUpTitle = "Join"\nlet signUpEnabled = false\n'}))
        self.clear(r)

    def test_ai001_swift_openai_endpoint(self):
        r = self.scan(swift_app({'Demo/AI.swift': 'let url = URL(string: "https://api.openai.com/v1/responses")!\n'}))
        self.flagged(r, 'IOS-AI-001', file='Demo/AI.swift', line=1)
        self.assertEqual(r.verdict(), 'HIGH')

    def test_ai001_expo_anthropic_sdk(self):
        r = self.scan(expo_app({'App.tsx': "import Anthropic from '@anthropic-ai/sdk';\n"}, deps={'@anthropic-ai/sdk': '^0.30.0'}))
        self.flagged(r, 'IOS-AI-001', file='App.tsx', line=1)

    def test_ai001_flutter_gemini_endpoint(self):
        r = self.scan(flutter_app({'lib/ai.dart': "const host = 'https://generativelanguage.googleapis.com/v1beta';\n"}))
        self.flagged(r, 'IOS-AI-001', file='lib/ai.dart')

    def test_ai001_every_provider_host(self):
        for host in ('api.anthropic.com', 'openrouter.ai', 'api.x.ai', 'api.groq.com'):
            with self.subTest(host=host):
                r = self.scan(rn_app({'src/ai.ts': "const u = 'https://%s/v1';\n" % host}))
                self.flagged(r, 'IOS-AI-001', file='src/ai.ts', line=1)

    def test_ai001_tn_consent_flag(self):
        r = self.scan(swift_app({'Demo/AI.swift': 'let url = URL(string: "https://api.openai.com/v1/responses")!\n'
                                                  '@AppStorage("aiConsent") var aiConsent = false\n',
                                 'Demo/PrivacyInfo.xcprivacy': manifest('UserDefaults')}))
        self.clear(r)

    def test_ai001_tn_disclosure_copy(self):
        r = self.scan(expo_app({'App.tsx': "const u = 'https://api.anthropic.com/v1';\n"
                                           "const notice = 'Your notes are sent to Anthropic to write the summary.';\n"}))
        self.quiet(r, 'IOS-AI-001')

    def test_ai001_trap_server_side_code_and_comments(self):
        r = self.scan(expo_app({'server/index.ts': "const u = 'https://api.openai.com/v1/chat/completions';\n",
                                'supabase/functions/chat/index.ts': "import Anthropic from '@anthropic-ai/sdk';\n",
                                'App.tsx': "// we proxy api.openai.com through our backend\nconst u = 'https://api.demo.app/chat';\n"}))
        self.clear(r)

    def test_ai001_trap_consent_only_in_comment_does_not_count(self):
        r = self.scan(rn_app({'src/ai.ts': "// aiConsent is checked elsewhere\nconst u = 'https://api.openai.com/v1';\n"}))
        self.flagged(r, 'IOS-AI-001', file='src/ai.ts', line=2)

    def test_ai002_ugc_posting(self):
        r = self.scan(swift_app({'Demo/Feed.swift': 'func send() {\n    api.createPost(text)\n}\n'}))
        self.flagged(r, 'IOS-AI-002', file='Demo/Feed.swift', line=2)
        self.assertEqual(r.verdict(), 'WARN')

    def test_ai002_ai_chat_generation(self):
        r = self.scan(rn_app({'src/chat.ts': "const r = await fetch(API + '/chat/completions', { method: 'POST' });\n"}))
        self.flagged(r, 'IOS-AI-002', file='src/chat.ts', line=1)

    def test_ai002_tn_moderation_present(self):
        r = self.scan(swift_app({'Demo/Feed.swift': 'func send() { api.createPost(text) }\nfunc reportContent(_ id: String) {}\nfunc blockUser(_ id: String) {}\n'}))
        self.clear(r)

    def test_ai002_tn_flutter_moderation(self):
        r = self.scan(flutter_app({'lib/feed.dart': "Future<void> addComment(String t) async {}\nFuture<void> reportPost(String id) async {}\n"}))
        self.clear(r)

    def test_ai002_trap_comment_and_tests(self):
        r = self.scan(swift_app({'Demo/Feed.swift': '// api.createPost(text)\nlet createPostTitle = "New"\n',
                                 'DemoTests/FeedTests.swift': 'api.createPost("x")\n'}))
        self.clear(r)

    def test_meta002_login_reminder(self):
        r = self.scan(swift_app({'Demo/LoginView.swift': 'struct LoginView: View {\n    func go() { Auth.auth().signIn(withEmail: e, password: p) }\n}\n'}))
        hits = self.flagged(r, 'IOS-META-002', file='Demo/LoginView.swift')
        self.assertEqual(len(hits), 1)
        self.assertEqual(r.verdict(), 'WARN')

    def test_meta002_expo_and_flutter_login(self):
        self.flagged(self.scan(expo_app({'App.tsx': "await supabase.auth.signInWithPassword({ email, password });\n"})), 'IOS-META-002')
        self.flagged(self.scan(flutter_app({'lib/a.dart': "await auth.signInWithEmailAndPassword(email: e, password: p);\n"})), 'IOS-META-002')

    def test_meta002_tn_demo_account_in_fastlane_metadata(self):
        r = self.scan(swift_app({
            'Demo/LoginView.swift': 'struct LoginView: View {}\n',
            'fastlane/metadata/review_information/demo_user.txt': 'reviewer@demo.app\n',
            'fastlane/metadata/review_information/demo_password.txt': 'hunter22\n',
            'fastlane/metadata/en-US/name.txt': 'Demo\n',
            'fastlane/metadata/en-US/privacy_url.txt': 'https://demo.app/privacy\n',
            'fastlane/metadata/en-US/support_url.txt': 'https://demo.app/support\n'}))
        self.clear(r)

    def test_meta002_trap_no_login_and_comment(self):
        r = self.scan(swift_app({'Demo/A.swift': '// LoginView was removed; signIn() is gone\nlet blogIndex = catalog(1)\n'}))
        self.clear(r)


# ----------------------------------------------------------------------------- in-app purchase

class TestPurchases(PreflightCase):
    def test_iap001_storekit2_without_restore(self):
        r = self.scan(swift_app({'Demo/Store.swift': 'import StoreKit\n\nfunc buy(_ p: Product) async throws {\n    _ = try await p.purchase()\n}\n'}))
        self.flagged(r, 'IOS-IAP-001', file='Demo/Store.swift', line=4)
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_iap001_revenuecat_react_native(self):
        r = self.scan(rn_app({'src/pay.ts': "import Purchases from 'react-native-purchases';\nPurchases.purchasePackage(pkg);\n"}))
        self.flagged(r, 'IOS-IAP-001', file='src/pay.ts', line=1)

    def test_iap001_expo_iap_dependency(self):
        r = self.scan(expo_app(deps={'expo-iap': '^2.0.0'}))
        self.flagged(r, 'IOS-IAP-001', file='package.json')

    def test_iap001_flutter_in_app_purchase(self):
        r = self.scan(flutter_app({'lib/pay.dart': "import 'package:in_app_purchase/in_app_purchase.dart';\n"
                                                   "void buy() => InAppPurchase.instance.buyNonConsumable(purchaseParam: p);\n"},
                                  deps=('in_app_purchase',)))
        self.flagged(r, 'IOS-IAP-001', file='lib/pay.dart', line=1)

    def test_iap001_tn_restore_variants(self):
        for restore in ('try await AppStore.sync()', 'SKPaymentQueue.default().restoreCompletedTransactions()',
                        'Purchases.shared.restorePurchases { _, _ in }'):
            with self.subTest(restore=restore):
                r = self.scan(swift_app({'Demo/Store.swift': 'import StoreKit\nfunc buy(_ p: Product) async throws { _ = try await p.purchase() }\n'
                                                             'func restore() async throws { %s }\n' % restore}))
                self.clear(r)

    def test_iap001_tn_react_native_and_flutter_restore(self):
        self.clear(self.scan(rn_app({'src/pay.ts': "import Purchases from 'react-native-purchases';\n"
                                                   "export const restore = () => Purchases.restorePurchases();\n"})))
        self.clear(self.scan(flutter_app({'lib/pay.dart': "import 'package:in_app_purchase/in_app_purchase.dart';\n"
                                                          "Future<void> restore() => InAppPurchase.instance.restorePurchases();\n"})))

    def test_iap001_trap_storekit_import_for_review_prompt_only(self):
        r = self.scan(swift_app({'Demo/Rate.swift': 'import StoreKit\n\nfunc rate(scene: UIWindowScene) { SKStoreReviewController.requestReview(in: scene) }\n'}))
        self.clear(r)

    def test_iap001_trap_restore_in_comment_does_not_count(self):
        r = self.scan(swift_app({'Demo/Store.swift': 'import StoreKit\n// TODO: restorePurchases\nfunc buy(_ p: Product) async throws { _ = try await p.purchase() }\n'}))
        self.flagged(r, 'IOS-IAP-001', line=3)

    def test_iap001_trap_purchase_code_in_tests_and_node_modules(self):
        r = self.scan(rn_app({'__tests__/pay.test.ts': "import Purchases from 'react-native-purchases';\n",
                              'node_modules/react-native-purchases/index.js': "export default 'react-native-purchases';\n"}))
        self.clear(r)

    def test_iap002_paywall_without_legal_links(self):
        r = self.scan(swift_app({'Demo/Paywall.swift': 'import StoreKit\nstruct Paywall: View {\n    var body: some View {\n'
                                                       '        SubscriptionStoreView(groupID: "1").storeButton(.visible, for: .restorePurchases)\n    }\n}\n'}))
        hits = self.flagged(r, 'IOS-IAP-002', file='Demo/Paywall.swift', line=4)
        self.assertIn('Terms of Use', hits[0]['detail'])
        self.assertIn('Privacy Policy', hits[0]['detail'])
        self.assertEqual(r.verdict(), 'HIGH')

    def test_iap002_only_privacy_link_present(self):
        r = self.scan(rn_app({'src/Paywall.tsx': "const o = await Purchases.getOfferings();\nconst privacyPolicy = 'https://demo.app/privacy';\n"
                                                 "export const restore = () => Purchases.restorePurchases();\n"}))
        detail = self.flagged(r, 'IOS-IAP-002', file='src/Paywall.tsx', line=1)[0]['detail']
        self.assertIn('Terms of Use', detail)
        self.assertNotIn('Privacy Policy', detail)

    def test_iap002_tn_links_present(self):
        r = self.scan(swift_app({'Demo/Paywall.swift': 'let v = SubscriptionStoreView(groupID: "1").storeButton(.visible, for: .restorePurchases)\n',
                                 'Demo/Legal.swift': 'let terms = URL(string: "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/")!\n'
                                                     'let privacy = URL(string: "https://demo.app/privacy-policy")!\n'}))
        self.clear(r)

    def test_iap002_tn_flutter_links(self):
        r = self.scan(flutter_app({'lib/paywall.dart': "final period = product.subscriptionPeriod;\n"
                                                       "const termsOfService = 'https://demo.app/terms';\nconst privacyPolicy = 'https://demo.app/privacy';\n"}))
        self.quiet(r, 'IOS-IAP-002')

    def test_iap002_trap_preview_only_paywall_and_commented_links(self):
        r = self.scan(swift_app({'Demo/Home.swift': 'import SwiftUI\nstruct Home: View { var body: some View { Text("Hi") } }\n'
                                                    '#Preview("Paywall") {\n    PaywallView(offering: .mock)\n}\n'
                                                    'struct Home_Previews: PreviewProvider {\n    static var previews: some View { PaywallView() }\n}\n'}))
        self.clear(r)
        r = self.scan(swift_app({'Demo/P.swift': '// termsOfService and privacyPolicy links go here\nlet v = PaywallView()\n'}))
        self.flagged(r, 'IOS-IAP-002', line=2)

    def test_iap003_stripe_without_iap(self):
        r = self.scan(swift_app({'Demo/Pay.swift': 'import Stripe\n\nlet sheet = PaymentSheet(paymentIntentClientSecret: s, configuration: c)\n'}))
        self.flagged(r, 'IOS-IAP-003', file='Demo/Pay.swift', line=1)
        self.assertEqual(r.verdict(), 'HIGH')

    def test_iap003_react_native_stripe_dependency(self):
        r = self.scan(rn_app(deps={'@stripe/stripe-react-native': '^0.38.0'}))
        self.flagged(r, 'IOS-IAP-003', file='package.json')

    def test_iap003_flutter_stripe(self):
        r = self.scan(flutter_app(deps=('flutter_stripe',)))
        self.flagged(r, 'IOS-IAP-003', file='pubspec.yaml')

    def test_iap003_other_processors(self):
        for sdk in ('PayPal', 'Braintree', 'Razorpay', 'Paddle', 'LemonSqueezy'):
            with self.subTest(sdk=sdk):
                self.flagged(self.scan(swift_app({'Demo/Pay.swift': 'let client = %s.Client()\n' % sdk})), 'IOS-IAP-003')

    def test_iap003_tn_storekit_also_present(self):
        r = self.scan(swift_app({'Demo/Pay.swift': 'import Stripe\nimport StoreKit\nfunc restore() async throws { try await AppStore.sync() }\n'}))
        self.clear(r)

    def test_iap003_trap_lowercase_words_comments_and_server(self):
        r = self.scan(rn_app({'src/ui.ts': "const stripes = ['odd', 'even']; const paddleSpeed = 4; // Stripe\n",
                              'server/billing.ts': "import Stripe from 'stripe';\n",
                              'backend/pay.ts': "import Stripe from 'stripe';\n"}))
        self.clear(r)


# ----------------------------------------------------------------------------- build hygiene

class TestBuildHygiene(PreflightCase):
    def test_build001_swift_localhost(self):
        r = self.scan(swift_app({'Demo/API.swift': 'enum API {\n    static let base = "http://localhost:8080/v1"\n}\n'}))
        self.flagged(r, 'IOS-BUILD-001', file='Demo/API.swift', line=2)
        self.quiet(r, 'IOS-BUILD-005')
        self.assertEqual(r.verdict(), 'BLOCKED')

    def test_build001_all_dev_hosts(self):
        for url in ('http://127.0.0.1:3000', 'http://10.0.2.2:8080/api', 'https://ab12cd.ngrok.io/hook',
                    'https://quick-fox.ngrok-free.app', 'ws://localhost:9090'):
            with self.subTest(url=url):
                r = self.scan(rn_app({'src/config.ts': "export const BASE = '%s';\n" % url}))
                self.flagged(r, 'IOS-BUILD-001', file='src/config.ts', line=1)

    def test_build001_flutter_emulator_host(self):
        r = self.scan(flutter_app({'lib/config.dart': "const base = 'http://10.0.2.2:8000';\n"}))
        self.flagged(r, 'IOS-BUILD-001', file='lib/config.dart', line=1)

    def test_build001_tn_production_url(self):
        self.clear(self.scan(swift_app({'Demo/API.swift': 'let base = "https://api.demo.app/v1"\n'})))

    def test_build001_trap_swift_if_debug(self):
        r = self.scan(swift_app({'Demo/API.swift': '#if DEBUG\nlet base = "http://localhost:8080"\n#else\nlet base = "https://api.demo.app"\n#endif\n'}))
        self.clear(r)

    def test_build001_else_branch_of_if_debug_is_production(self):
        r = self.scan(swift_app({'Demo/API.swift': '#if DEBUG\nlet base = "https://staging.demo.app"\n#else\nlet base = "http://localhost:8080"\n#endif\n'}))
        self.flagged(r, 'IOS-BUILD-001', line=4)

    def test_build001_if_not_debug_branch_is_production(self):
        r = self.scan(swift_app({'Demo/API.swift': '#if !DEBUG\nlet base = "http://localhost:1"\n#else\nlet base = "http://localhost:2"\n#endif\n'}))
        hits = self.flagged(r, 'IOS-BUILD-001')
        self.assertEqual([h['line'] for h in hits], [2])

    def test_build001_trap_nested_conditionals_and_objc_ifdef(self):
        r = self.scan(swift_app({
            'Demo/API.swift': '#if DEBUG\n#if targetEnvironment(simulator)\nlet a = "http://localhost:1"\n#else\nlet a = "http://127.0.0.1:2"\n#endif\n'
                              'let b = "http://localhost:3"\n#endif\nlet c = "https://api.demo.app"\n',
            'Demo/Config.m': '#ifdef DEBUG\nNSString *base = @"http://localhost:8080";\n#else\nNSString *base = @"https://api.demo.app";\n#endif\n'}))
        self.clear(r)

    def test_build001_trap_javascript_dev_branches(self):
        r = self.scan(rn_app({'src/config.ts': '''const A = __DEV__ ? 'http://localhost:3000' : 'https://api.demo.app';
const B = __DEV__
  ? 'http://127.0.0.1:3000'
  : 'https://api.demo.app';
let C = 'https://api.demo.app';
if (__DEV__) {
  C = 'http://localhost:4000';
  console.log({ url: 'http://10.0.2.2:1' });
}
if (!__DEV__) { C = 'https://api.demo.app'; } else { C = 'http://localhost:5000'; }
const D = !__DEV__ ? 'https://api.demo.app' : 'http://localhost:6000';
__DEV__ && connect('ws://localhost:8097');
''', 'src/Menu.tsx': "export const M = () => <View>{__DEV__ && <Debug url=\"http://localhost:7000\" />}</View>;\n"}))
        self.clear(r)

    def test_build001_production_side_of_javascript_ternary_is_checked(self):
        r = self.scan(rn_app({'src/config.ts': "const A = __DEV__ ? 'https://staging.demo.app' : 'http://localhost:3000';\n"
                                               "if (__DEV__) { log(1); } else { connect('http://127.0.0.1:1'); }\n"}))
        self.assertEqual([h['line'] for h in self.flagged(r, 'IOS-BUILD-001')], [1, 2])

    def test_build001_trap_flutter_debug_mode(self):
        r = self.scan(flutter_app({'lib/config.dart': "import 'package:flutter/foundation.dart';\n"
                                                      "const base = kDebugMode ? 'http://10.0.2.2:8000' : 'https://api.demo.app';\n"
                                                      "void init() {\n  if (kDebugMode) {\n    useEmulator('http://localhost:9099');\n  }\n}\n"}))
        self.clear(r)

    def test_build001_trap_comments_tests_and_tooling(self):
        r = self.scan(rn_app({
            'src/config.ts': "// const BASE = 'http://localhost:3000';\n/* http://127.0.0.1:1 */\nexport const BASE = 'https://api.demo.app';\n",
            'src/__tests__/api.test.ts': "const BASE = 'http://localhost:3000';\n",
            'src/__mocks__/server.ts': "const BASE = 'http://localhost:3000';\n",
            'fixtures/env.ts': "const BASE = 'http://localhost:3000';\n",
            'metro.config.js': "module.exports = { server: 'http://localhost:8081' };\n",
            'scripts/dev.js': "fetch('http://localhost:8081/status');\n",
            'node_modules/x/index.js': "fetch('http://localhost:1');\n",
            'ios/Pods/X/x.m': '@"http://localhost:1";\n',
            'ios/build/gen.m': '@"http://localhost:1";\n',
        }))
        self.clear(r)

    def test_build001_trap_url_like_string_inside_block_comment_and_multiline_string(self):
        r = self.scan(swift_app({'Demo/Doc.swift': '/**\n Run the mock server at http://localhost:8080 first.\n */\n'
                                                   'let help = """\n  Visit https://demo.app/help // not a comment\n  """\nlet after = "https://demo.app"\n'}))
        self.clear(r)

    def test_build002_each_secret_shape(self):
        for secret in (FAKE_OPENAI, FAKE_ANTHROPIC, FAKE_STRIPE, FAKE_GITHUB, FAKE_SLACK):
            with self.subTest(prefix=secret[:8]):
                r = self.scan(swift_app({'Demo/Keys.swift': 'enum Keys {\n    static let value = "%s"\n}\n' % secret}))
                hits = self.flagged(r, 'IOS-BUILD-002', file='Demo/Keys.swift', line=2)
                self.assertNotIn(secret, json.dumps(hits))
                self.assertEqual(r.verdict(), 'BLOCKED')

    def test_build002_expo_and_flutter(self):
        self.flagged(self.scan(expo_app({'App.tsx': "const key = '%s';\n" % FAKE_OPENAI})), 'IOS-BUILD-002', file='App.tsx', line=1)
        self.flagged(self.scan(flutter_app({'lib/k.dart': "const key = '%s';\n" % FAKE_STRIPE})), 'IOS-BUILD-002', file='lib/k.dart', line=1)

    def test_build002_tn_key_from_environment(self):
        r = self.scan(expo_app({'App.tsx': "const key = process.env.EXPO_PUBLIC_API_KEY;\nconst pk = 'pk_live_51H8publishablekeyisfine000';\n"}))
        self.clear(r)

    def test_build002_trap_placeholders_comments_debug_and_tests(self):
        fake_placeholder_openai = 'sk-' + 'proj-YOUR_OPENAI_API_KEY_GOES_HERE'
        fake_placeholder_stripe = 'sk_' + 'live_' + ('x' * 24)
        r = self.scan(swift_app({
            'Demo/Keys.swift': 'let a = "%s"\nlet b = "%s"\n'
                               '// let c = "%s"\n#if DEBUG\nlet d = "%s"\n#endif\nlet task = "sk-ant-short"\n'
                               % (fake_placeholder_openai, fake_placeholder_stripe, FAKE_OPENAI, FAKE_STRIPE),
            'DemoTests/KeyTests.swift': 'let e = "%s"\n' % FAKE_GITHUB}))
        self.clear(r)

    def test_build003_lorem_ipsum(self):
        r = self.scan(swift_app({'Demo/About.swift': 'import SwiftUI\nlet body = Text("Lorem ipsum dolor sit amet")\n'}))
        self.flagged(r, 'IOS-BUILD-003', file='Demo/About.swift', line=2)
        self.assertEqual(r.verdict(), 'HIGH')

    def test_build003_bypass_flags(self):
        for flag in ('skipLogin', 'bypassPaywall', 'debugBypass'):
            with self.subTest(flag=flag):
                r = self.scan(rn_app({'src/flags.ts': "export const flags = {\n  %s: true,\n};\n" % flag}))
                self.flagged(r, 'IOS-BUILD-003', file='src/flags.ts', line=2)

    def test_build003_flutter_placeholder(self):
        r = self.scan(flutter_app({'lib/about.dart': "const about = 'lorem ipsum dolor';\n"}))
        self.flagged(r, 'IOS-BUILD-003', file='lib/about.dart')

    def test_build003_tn_real_copy_and_flag_off(self):
        r = self.scan(swift_app({'Demo/About.swift': 'let body = "Track every receipt in one place."\nlet skipLogin = false\nvar bypassPaywall: Bool = false\n'}))
        self.clear(r)

    def test_build003_trap_debug_preview_dev_and_tests(self):
        r = self.scan(swift_app({
            'Demo/V.swift': 'import SwiftUI\n#if DEBUG\nlet skipLogin = true\n#endif\n'
                            '#Preview {\n    Text("Lorem ipsum dolor sit amet")\n}\n'
                            'struct V_Previews: PreviewProvider {\n    static var previews: some View {\n        Text("Lorem ipsum") }\n}\n'
                            '// bypassPaywall = true\n',
            'DemoTests/VTests.swift': 'let debugBypass = true\n'}))
        self.clear(r)
        r = self.scan(rn_app({'src/flags.ts': "export const skipLogin = __DEV__ ? true : false;\nif (__DEV__) { globalThis.bypassPaywall = true; }\n",
                              'src/x.test.tsx': "const t = 'Lorem ipsum';\n"}))
        self.clear(r)

    def test_build003_code_after_preview_block_is_still_checked(self):
        r = self.scan(swift_app({'Demo/V.swift': '#Preview {\n    Text("ok")\n}\nlet copy = "Lorem ipsum"\n'}))
        self.flagged(r, 'IOS-BUILD-003', line=4)

    def test_build004_private_selector(self):
        r = self.scan(swift_app({'Demo/Hack.swift': 'let sel = NSSelectorFromString("_setBackgroundStyle:")\n'}))
        self.flagged(r, 'IOS-BUILD-004', file='Demo/Hack.swift', line=1)
        self.assertEqual(r.verdict(), 'HIGH')

    def test_build004_private_class_and_suspend(self):
        r = self.scan(swift_app({'Demo/Hack.m': 'Class c = NSClassFromString(@"LSApplicationWorkspace");\n',
                                 'Demo/Quit.swift': 'func quit() {\n    UIApplication.shared.suspend()\n}\n'}))
        self.flagged(r, 'IOS-BUILD-004', file='Demo/Hack.m', line=1)
        self.flagged(r, 'IOS-BUILD-004', file='Demo/Quit.swift', line=2)

    def test_build004_tn_public_selector(self):
        r = self.scan(swift_app({'Demo/Ok.swift': 'let sel = NSSelectorFromString("reloadData")\nlet s2 = #selector(refresh)\n'}))
        self.clear(r)

    def test_build004_trap_comment_and_debug(self):
        r = self.scan(swift_app({'Demo/Ok.swift': '// NSSelectorFromString("_private") is not allowed\n#if DEBUG\nlet w = "LSApplicationWorkspace"\n#endif\n',
                                 'Pods/X/x.m': 'NSSelectorFromString(@"_hidden");\n'}))
        self.clear(r)

    def test_build005_swift_http_url(self):
        r = self.scan(swift_app({'Demo/API.swift': 'let a = 1\nlet url = URL(string: "http://api.demo-insecure.com/v1/items")!\n'}))
        hits = self.flagged(r, 'IOS-BUILD-005', file='Demo/API.swift', line=2)
        self.assertIn('api.demo-insecure.com', hits[0]['detail'])
        self.assertEqual(r.verdict(), 'HIGH')

    def test_build005_expo_react_native_flutter(self):
        self.flagged(self.scan(expo_app({'App.tsx': "fetch('http://cdn.demo-insecure.com/a.json');\n"})), 'IOS-BUILD-005', file='App.tsx')
        self.flagged(self.scan(rn_app({'src/a.ts': "const u = `http://cdn.demo-insecure.com/${id}`;\n"})), 'IOS-BUILD-005', file='src/a.ts')
        self.flagged(self.scan(flutter_app({'lib/a.dart': "final u = Uri.parse('http://cdn.demo-insecure.com');\n"})), 'IOS-BUILD-005', file='lib/a.dart')

    def test_build005_tn_https(self):
        self.clear(self.scan(swift_app({'Demo/API.swift': 'let url = URL(string: "https://api.demo.app/v1")!\n'})))

    def test_build005_trap_xml_namespaces_and_example_hosts(self):
        r = self.scan(swift_app({'Demo/Xml.swift': '''let dtd = "http://www.apple.com/DTDs/PropertyList-1.0.dtd"
let svg = "http://www.w3.org/2000/svg"
let android = "http://schemas.android.com/apk/res/android"
let soap = "http://schemas.xmlsoap.org/soap/envelope/"
let sample = "http://example.com/path"
let sample2 = "http://www.example.org"
let scheme = url.scheme == "http" || text.hasPrefix("http://")
let built = "http://\\(host)/path"
''', 'Demo/Main.storyboard': '<document xmlns="http://insecure-ns.demo.com/ib"/>\n'}))
        self.clear(r)

    def test_build005_trap_plist_dtd_is_never_flagged(self):
        files = swift_app()
        self.assertIn('http://www.apple.com/DTDs', files['Demo/Info.plist'])
        self.clear(self.scan(files))

    def test_build005_trap_comments_debug_tests_and_vendor(self):
        r = self.scan(swift_app({
            'Demo/A.swift': '// see http://old.demo-insecure.com/docs\n/* http://old.demo-insecure.com */\n'
                            '#if DEBUG\nlet u = "http://staging.demo-insecure.com"\n#endif\nlet ok = "https://demo.app" // http://x.demo-insecure.com\n',
            'DemoTests/ATests.swift': 'let u = "http://stub.demo-insecure.com"\n',
            'vendor/lib/a.m': '@"http://v.demo-insecure.com";\n',
            'Carthage/Build/a.m': '@"http://c.demo-insecure.com";\n',
            '.build/checkouts/a.swift': 'let u = "http://b.demo-insecure.com"\n',
            'DerivedData/a.swift': 'let u = "http://d.demo-insecure.com"\n'}))
        self.clear(r)

    def test_build005_template_and_interpolated_hosts_are_skipped(self):
        r = self.scan(rn_app({'src/a.ts': "const u = `http://${host}/x`;\nconst v = 'http://' + host;\n"}))
        self.clear(r)

    def test_line_numbers_survive_comment_stripping(self):
        src = '/*\n * header\n */\n\n// one\nlet a = 1 /* inline */\n\nlet url = "http://late.demo-insecure.com"\n'
        r = self.scan(swift_app({'Demo/A.swift': src}))
        self.flagged(r, 'IOS-BUILD-005', file='Demo/A.swift', line=8)


# ----------------------------------------------------------------------------- store metadata

GOOD_META = {
    'name.txt': 'Demo Receipts\n',
    'subtitle.txt': 'Expenses in seconds\n',
    'keywords.txt': 'receipt,expense,scanner,tax,budget\n',
    'description.txt': 'Scan receipts and file expenses in seconds.\nExport to CSV whenever you like.\n',
    'privacy_url.txt': 'https://demo.app/privacy\n',
    'support_url.txt': 'https://demo.app/support\n',
}


def meta_files(prefix='meta/en-US/', **override):
    files = dict(GOOD_META)
    for k, v in override.items():
        name = k + '.txt'
        if v is None:
            files.pop(name, None)
        else:
            files[name] = v
    return dict((prefix + k, v) for k, v in files.items())


class TestMetadata(PreflightCase):
    def audit(self, **override):
        files = swift_app(meta_files(**override))
        return self.scan(files, metadata='meta')

    def test_meta001_valid_metadata_is_clear(self):
        self.clear(self.audit())

    def test_meta001_name_too_long(self):
        r = self.audit(name='Demo Receipts - The Expense Tracker For Everyone\n')
        hits = self.flagged(r, 'IOS-META-001', file='meta/en-US/name.txt', line=1)
        self.assertEqual(len(hits), 1)
        self.assertIn('30', hits[0]['detail'])
        self.assertEqual(r.verdict(), 'HIGH')
        self.assertEqual(r.verdict(strict=True), 'BLOCKED')

    def test_meta001_name_of_exactly_30_characters_is_fine(self):
        self.clear(self.audit(name='A' * 30 + '\n', subtitle='B' * 30 + '\n', keywords='k' * 100 + '\n'))

    def test_meta001_subtitle_too_long(self):
        r = self.audit(subtitle='The fastest way to track every expense\n')
        self.flagged(r, 'IOS-META-001', file='meta/en-US/subtitle.txt')

    def test_meta001_keywords_too_long(self):
        r = self.audit(keywords=','.join(['keyword%d' % i for i in range(20)]) + '\n')
        hits = self.flagged(r, 'IOS-META-001', file='meta/en-US/keywords.txt')
        self.assertIn('100', hits[0]['detail'])

    def test_meta001_android_mention(self):
        r = self.audit(description='Scan receipts fast.\nAlso available as an Android app on Google Play.\n')
        self.flagged(r, 'IOS-META-001', file='meta/en-US/description.txt', line=2)

    def test_meta001_placeholder_url_and_ranking_claim(self):
        r = self.audit(description='The #1 receipt scanner.\nLearn more at https://example.com/demo\n')
        hits = self.flagged(r, 'IOS-META-001', file='meta/en-US/description.txt')
        self.assertEqual(sorted(h['line'] for h in hits), [1, 2])

    def test_meta001_bad_and_missing_urls(self):
        r = self.audit(privacy_url='demo.app/privacy\n', support_url=None)
        hits = [f for f in r.findings if f['rule_id'] == 'IOS-META-001']
        self.assertEqual(len(hits), 2)
        self.assertEqual(sorted(h['title'] for h in hits), ['Invalid privacy url', 'Missing support url'])
        self.assertTrue(all(h['file'] for h in hits))

    def test_meta001_trap_harmless_words(self):
        r = self.audit(description='Our paranoid androids love it. Item #12 of 20 is a tip.\nOne tap, number crunching done.\n')
        self.clear(r)

    def test_meta001_flat_directory_layout(self):
        files = swift_app(meta_files(prefix='store/', name='X' * 31 + '\n'))
        self.flagged(self.scan(files, metadata='store'), 'IOS-META-001', file='store/name.txt')

    def test_meta001_json_metadata(self):
        good = {'name': 'Demo Receipts', 'subtitle': 'Expenses in seconds', 'keywords': 'receipt,expense',
                'description': 'Scan receipts.', 'privacy_url': 'https://demo.app/privacy',
                'support_url': 'https://demo.app/support'}
        self.clear(self.scan(swift_app({'store.json': json.dumps(good)}), metadata='store.json'))
        bad = dict(good, name='N' * 40, description='Now on Android too.')
        r = self.scan(swift_app({'store.json': json.dumps(bad)}), metadata='store.json')
        self.assertEqual(len(self.flagged(r, 'IOS-META-001', file='store.json')), 2)

    def test_meta001_eas_store_config_json(self):
        cfg = {'apple': {'info': {'en-US': {'title': 'T' * 31, 'subtitle': 'Fine', 'keywords': ['a', 'b'],
                                            'description': 'Fine.', 'privacyPolicyUrl': 'https://demo.app/p',
                                            'supportUrl': 'https://demo.app/s'}}}}
        r = self.scan(expo_app({'store.config.json': json.dumps(cfg)}), metadata='store.config.json')
        self.assertEqual(len(self.flagged(r, 'IOS-META-001')), 1)

    def test_meta001_fastlane_metadata_is_found_automatically(self):
        files = swift_app(meta_files(prefix='fastlane/metadata/en-US/', subtitle='S' * 31 + '\n'))
        r = self.scan(files)
        self.flagged(r, 'IOS-META-001', file='fastlane/metadata/en-US/subtitle.txt')

    def test_meta001_trap_android_metadata_folder_is_ignored(self):
        files = swift_app(meta_files(prefix='fastlane/metadata/en-US/'))
        files['fastlane/metadata/android/en-US/name.txt'] = 'An Android title that is far longer than thirty characters\n'
        files['fastlane/metadata/android/en-US/description.txt'] = 'Get it on Google Play.\n'
        self.clear(self.scan(files))

    def test_meta001_not_run_without_metadata(self):
        self.quiet(self.scan(swift_app()), 'IOS-META-001')

    def test_meta001_empty_metadata_directory(self):
        r = self.scan(swift_app({'meta/README': 'empty\n'}), metadata='meta')
        self.assertEqual([f['title'] for f in r.findings], ['Store metadata not found'])

    def test_missing_metadata_directory_is_an_error(self):
        with self.assertRaises(pf.PreflightError):
            self.scan(swift_app(), metadata='does-not-exist')


# ----------------------------------------------------------------------------- ignore mechanisms

class TestIgnores(PreflightCase):
    BAD = 'let url = "http://api.demo-insecure.com"'

    def test_inline_ignore_same_line(self):
        r = self.scan(swift_app({'Demo/A.swift': self.BAD + ' // preflight-ignore: IOS-BUILD-005\n'}))
        self.clear(r)
        self.assertEqual(r.suppressed, 1)

    def test_inline_ignore_long_form_on_previous_line(self):
        r = self.scan(swift_app({'Demo/A.swift': '// stringer-preflight-ignore: IOS-BUILD-005 (legacy partner API)\n' + self.BAD + '\n'}))
        self.clear(r)
        self.assertEqual(r.suppressed, 1)

    def test_inline_ignore_only_covers_its_own_line(self):
        r = self.scan(swift_app({'Demo/A.swift': self.BAD + ' // preflight-ignore: IOS-BUILD-005\n\n' + self.BAD + '\n'}))
        self.assertEqual([h['line'] for h in self.flagged(r, 'IOS-BUILD-005')], [3])

    def test_inline_ignore_for_another_rule_does_not_apply(self):
        r = self.scan(swift_app({'Demo/A.swift': self.BAD + ' // preflight-ignore: IOS-BUILD-001\n'}))
        self.flagged(r, 'IOS-BUILD-005')
        self.assertEqual(r.suppressed, 0)

    def test_inline_ignore_multiple_rules_and_all(self):
        r = self.scan(swift_app({'Demo/A.swift': 'let u = "http://localhost:1"; let t = "Lorem ipsum" // preflight-ignore: IOS-BUILD-001, IOS-BUILD-003\n'}))
        self.clear(r)
        r = self.scan(swift_app({'Demo/A.swift': '// preflight-ignore: all\nlet u = "http://localhost:1"; let t = "Lorem ipsum"\n'}))
        self.clear(r)

    def test_inline_ignore_in_javascript_dart_and_yaml(self):
        self.clear(self.scan(rn_app({'src/a.ts': "const u = 'http://api.demo-insecure.com'; // preflight-ignore: IOS-BUILD-005\n"})))
        self.clear(self.scan(flutter_app({'lib/a.dart': "// preflight-ignore: IOS-BUILD-005\nconst u = 'http://api.demo-insecure.com';\n"})))
        files = flutter_app(deps=('flutter_stripe',))
        files['pubspec.yaml'] = files['pubspec.yaml'].replace('  flutter_stripe: ^1.0.0', '  flutter_stripe: ^1.0.0 # preflight-ignore: IOS-IAP-003')
        self.clear(self.scan(files))

    def test_config_ignore_rules(self):
        r = self.scan(swift_app({'Demo/A.swift': self.BAD + '\nlet c = AVCaptureDevice.default(for: .video)\n',
                                 '.stringers-preflight.json': json.dumps({'ignore_rules': ['IOS-BUILD-005']})}))
        self.quiet(r, 'IOS-BUILD-005')
        self.flagged(r, 'IOS-PLIST-001')
        self.assertEqual(r.suppressed, 1)

    def test_config_ignore_paths_prefix_and_glob(self):
        files = swift_app({'Examples/Sample.swift': self.BAD + '\n', 'Demo/Generated/Api.generated.swift': self.BAD + '\n',
                           'Demo/A.swift': self.BAD + '\n',
                           '.stringers-preflight.json': json.dumps({'ignore_paths': ['Examples/', '*.generated.swift']})})
        hits = self.flagged(self.scan(files), 'IOS-BUILD-005')
        self.assertEqual([h['file'] for h in hits], ['Demo/A.swift'])

    def test_config_ignored_path_does_not_provide_mitigations(self):
        files = swift_app({'Demo/Join.swift': 'func join() { api.signUp(form) }\n', 'Legacy/Old.swift': 'func deleteAccount() {}\n',
                           '.stringers-preflight.json': json.dumps({'ignore_paths': ['Legacy']})})
        self.flagged(self.scan(files), 'IOS-AUTH-002')

    def test_invalid_config_is_reported(self):
        with self.assertRaises(pf.PreflightError):
            self.scan(swift_app({'.stringers-preflight.json': '{oops'}))


# ----------------------------------------------------------------------------- engine internals

class TestEngine(PreflightCase):
    def test_all_26_rules_are_defined(self):
        self.assertEqual(len(pf.RULES), 26)
        for rule_id, (severity, guideline, title, fix) in pf.RULES.items():
            self.assertRegex(rule_id, r'^IOS-(PRIV|PLIST|AUTH|AI|IAP|BUILD|META)-\d{3}$')
            self.assertIn(severity, pf.SEVERITIES)
            self.assertTrue(guideline and title and fix)

    def test_strip_comments_keeps_length_and_strings(self):
        src = 'let a = "http://x.io" // tail\n/* block\n more */ let b = \'//not\'\n'
        nc, code = pf.strip_comments(src)
        self.assertEqual(len(nc), len(src))
        self.assertEqual(len(code), len(src))
        self.assertEqual(nc.count('\n'), src.count('\n'))
        self.assertIn('"http://x.io"', nc)
        self.assertNotIn('tail', nc)
        self.assertNotIn('block', nc)
        self.assertIn("'//not'", nc)
        self.assertNotIn('x.io', code)

    def test_unterminated_comment_and_string_do_not_hang(self):
        nc, _ = pf.strip_comments('let a = "open\nlet b = 2 /* never closed\nlet c = 3')
        self.assertIn('let b = 2', nc)
        self.assertNotIn('let c', nc)

    def test_production_text_masks_debug_only(self):
        out = pf.production_text('A\n#if DEBUG\nB\n#elseif BETA\nC\n#else\nD\n#endif\nE\n', '.swift')
        self.assertEqual(out.split('\n'), ['A', '', '', '', 'C', '', 'D', '', 'E', ''])

    def test_test_path_detection(self):
        for p in ('DemoTests/A.swift', 'DemoUITests/A.swift', 'Tests/A.swift', 'src/__tests__/a.ts', 'src/a.test.tsx',
                  'src/a.spec.ts', '__mocks__/a.ts', 'fixtures/a.json', 'test/a_test.dart', 'integration_test/a.dart',
                  'Demo/LoginTests.swift', 'Demo/LoginTest.swift'):
            self.assertTrue(pf.is_test_path(p), p)
        for p in ('Demo/Login.swift', 'src/contest/a.ts', 'src/latest.ts', 'lib/testimonials.dart', 'Demo/Attestation.swift'):
            self.assertFalse(pf.is_test_path(p), p)

    def test_findings_are_sorted_by_severity(self):
        r = self.scan(swift_app({'Demo/A.swift': 'let t = "Lorem ipsum"\nfunc send() { api.createPost(t) }\nlet u = "http://localhost:1"\n'}))
        self.assertEqual([f['severity'] for f in r.findings], ['CRITICAL', 'HIGH', 'WARN'])

    def test_repeated_occurrences_are_capped(self):
        src = ''.join('let u%d = "http://h%d.demo-insecure.com"\n' % (i, i) for i in range(60))
        r = self.scan(swift_app({'Demo/A.swift': src}))
        self.assertEqual(len(self.flagged(r, 'IOS-BUILD-005')), pf.MAX_PER_RULE)

    def test_scan_is_read_only(self):
        root = self.project(swift_app({'Demo/A.swift': 'let u = "http://localhost:1"\n'}))
        before = sorted((dp, sorted(fn)) for dp, _, fn in os.walk(root))
        pf.scan(root)
        self.assertEqual(before, sorted((dp, sorted(fn)) for dp, _, fn in os.walk(root)))

    def test_oversized_and_non_utf8_files_are_tolerated(self):
        r = self.scan(swift_app({'Demo/Big.swift': 'let u = "http://localhost:1"\n' + '// pad\n' * 300000,
                                 'Demo/Latin.swift': b'let s = "caf\xe9"\nlet u = "http://localhost:1"\n'}))
        self.assertEqual([f['file'] for f in self.flagged(r, 'IOS-BUILD-001')], ['Demo/Latin.swift'])


# ----------------------------------------------------------------------------- command line

BUGGY = {'Demo/Cam.swift': 'import AVFoundation\nlet device = AVCaptureDevice.default(for: .video)\n'}
HIGH_ONLY = {'Demo/A.swift': 'let u = "http://api.demo-insecure.com"\n'}
WARN_ONLY = {'Demo/Feed.swift': 'func send() { api.createPost(text) }\n'}


class TestCommandLine(PreflightCase):
    def run_cli(self, *args, stdin='', env=None, cwd=None):
        full_env = dict(os.environ)
        full_env.pop('STRINGER_PREFLIGHT_OK', None)
        full_env.update(env or {})
        p = subprocess.run([sys.executable, '-B', CLI] + list(args), input=stdin, capture_output=True, text=True,
                           env=full_env, cwd=cwd, timeout=30)
        return p.returncode, p.stdout, p.stderr

    def test_cli_is_executable_single_file(self):
        self.assertTrue(os.access(CLI, os.X_OK))
        with open(CLI) as f:
            self.assertEqual(f.readline().strip(), '#!/usr/bin/env python3')

    def test_version(self):
        code, out, _ = self.run_cli('--version')
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), 'stringer-preflight ' + pf.VERSION)

    def test_clear_project_exits_0(self):
        code, out, err = self.run_cli(self.project(swift_app()))
        self.assertEqual((code, err), (0, ''))
        self.assertIn('Verdict: CLEAR', out)
        self.assertIn('Manual checks', out)

    def test_default_project_dir_is_cwd(self):
        code, out, _ = self.run_cli(cwd=self.project(swift_app(BUGGY)))
        self.assertEqual(code, 2)
        self.assertIn('IOS-PLIST-001', out)

    def test_critical_exits_2_with_report(self):
        code, out, _ = self.run_cli(self.project(swift_app(BUGGY)))
        self.assertEqual(code, 2)
        self.assertIn('Verdict: BLOCKED', out)
        self.assertIn('Demo/Cam.swift:2', out)
        self.assertIn('Apple 5.1.1', out)

    def test_high_exits_0_unless_strict(self):
        root = self.project(swift_app(HIGH_ONLY))
        code, out, _ = self.run_cli(root)
        self.assertEqual(code, 0)
        self.assertIn('Verdict: HIGH', out)
        code, out, _ = self.run_cli(root, '--strict')
        self.assertEqual(code, 2)
        self.assertIn('Verdict: BLOCKED', out)

    def test_warn_exits_0_even_when_strict(self):
        root = self.project(swift_app(WARN_ONLY))
        code, out, _ = self.run_cli(root, '--strict')
        self.assertEqual(code, 0)
        self.assertIn('Verdict: WARN', out)

    def test_json_report_shape(self):
        code, out, _ = self.run_cli(self.project(swift_app(BUGGY)), '--json')
        self.assertEqual(code, 2)
        data = json.loads(out)
        self.assertEqual(data['tool'], 'stringer-preflight')
        self.assertEqual(data['verdict'], 'BLOCKED')
        self.assertEqual(data['stacks'], ['swiftui'])
        self.assertEqual(data['summary']['critical'], 1)
        self.assertEqual(len(data['manual_checks']), 5)
        self.assertEqual(set(data['findings'][0]),
                         {'rule_id', 'severity', 'guideline', 'title', 'file', 'line', 'detail', 'fix'})
        self.assertEqual(data['findings'][0]['rule_id'], 'IOS-PLIST-001')

    def test_json_clear_report(self):
        code, out, _ = self.run_cli(self.project(expo_app()), '--json')
        data = json.loads(out)
        self.assertEqual((code, data['verdict'], data['findings']), (0, 'CLEAR', []))

    def test_min_severity_filters_display_not_exit_code(self):
        files = dict(BUGGY)
        files.update(HIGH_ONLY)
        files.update(WARN_ONLY)
        root = self.project(swift_app(files))
        code, out, _ = self.run_cli(root, '--json', '--min-severity', 'critical')
        data = json.loads(out)
        self.assertEqual(code, 2)
        self.assertEqual([f['severity'] for f in data['findings']], ['CRITICAL'])
        self.assertEqual((data['summary']['high'], data['summary']['warn']), (1, 1))
        code, out, _ = self.run_cli(root, '--json', '--min-severity', 'high')
        self.assertEqual([f['severity'] for f in json.loads(out)['findings']], ['CRITICAL', 'HIGH'])
        code, out, _ = self.run_cli(self.project(swift_app(HIGH_ONLY)), '--strict', '--min-severity', 'critical')
        self.assertEqual(code, 2)
        self.assertIn('hidden by --min-severity', out)

    def test_metadata_option(self):
        root = self.project(swift_app(meta_files(name='N' * 40 + '\n')))
        code, out, _ = self.run_cli(root, '--metadata', os.path.join(root, 'meta'), '--json')
        self.assertEqual(code, 0)
        self.assertEqual([f['rule_id'] for f in json.loads(out)['findings']], ['IOS-META-001'])
        code, _, _ = self.run_cli(root, '--metadata', os.path.join(root, 'meta'), '--strict')
        self.assertEqual(code, 2)

    def test_usage_errors_exit_1(self):
        code, out, err = self.run_cli('/no/such/project/dir')
        self.assertEqual((code, out), (1, ''))
        self.assertIn('does not exist', err)
        self.assertEqual(self.run_cli('--no-such-flag')[0], 1)
        self.assertEqual(self.run_cli('.', '--min-severity', 'loud')[0], 1)
        root = self.project(swift_app())
        self.assertEqual(self.run_cli(root, '--metadata', os.path.join(root, 'nope'))[0], 1)
        self.assertEqual(self.run_cli(self.project(swift_app({'.stringers-preflight.json': '['})))[0], 1)

    def test_scan_does_not_leave_bytecode_next_to_cli(self):
        self.run_cli('--version')
        leftovers = [n for n in os.listdir(os.path.dirname(CLI)) if n.endswith('.pyc') or n == '__pycache__']
        self.assertEqual(leftovers, [])


# ----------------------------------------------------------------------------- hook mode

SUBMIT_COMMANDS = [
    'eas submit',
    'eas submit --platform ios --latest',
    'npx eas-cli submit -p ios',
    'npx --yes eas-cli@latest submit',
    'eas build --platform ios --auto-submit',
    'fastlane deliver',
    'fastlane pilot upload',
    'fastlane --env prod pilot',
    'fastlane ios release',
    'fastlane ios beta --env production',
    'bundle exec fastlane ios submit version:1.2.0',
    'fastlane run upload_to_app_store',
    'fastlane run upload_to_testflight',
    'fastlane appstore',
    'fastlane testflight',
    'xcrun altool --upload-app -f Demo.ipa -t ios -u me --password x',
    'xcrun notarytool submit Demo.zip --wait',
    'xcrun iTMSTransporter -m upload -assetFile Demo.ipa',
    'xcodebuild -exportArchive -archivePath build/Demo.xcarchive -exportPath out -exportOptionsPlist e.plist',
    'xcodebuild -workspace Demo.xcworkspace -scheme Demo -configuration Release archive',
    'flutter build ipa',
    'flutter build ipa --release --obfuscate',
    'fvm flutter build ipa',
    'FASTLANE_SKIP_UPDATE_CHECK=1 fastlane deliver --force',
    'npm run lint && eas submit -p ios',
    'git pull; fastlane deliver',
    'yarn test || true\nflutter build ipa',
]

SAFE_COMMANDS = [
    'git status',
    'npm test',
    'xcodebuild test -scheme Demo -destination "platform=iOS Simulator,name=iPhone 16"',
    'xcodebuild -scheme Demo build',
    'xcodebuild test -archivePath build/archive -scheme Demo',
    'eas build --profile development',
    'eas build --platform ios',
    'eas update --branch production',
    'fastlane test',
    'fastlane ios test',
    'fastlane --env production lint',
    'fastlane android release',
    'fastlane match appstore_readonly:true',
    'flutter build apk',
    'flutter build ios --debug',
    'flutter test',
    'ls -la',
    'echo "eas submit"',
    'git commit -m "fastlane deliver now works; flutter build ipa too"',
    'grep -r "xcodebuild archive" docs/',
    'cat fastlane/Fastfile | grep deliver',
    'npm install eas-cli',
    'xcrun simctl list',
    'xcrun altool --list-apps',
    'xcrun notarytool history',
    'releases --submit',
    '',
]


class TestHook(PreflightCase):
    def setUp(self):
        self.buggy = self.project(swift_app(BUGGY))
        self.clean = self.project(swift_app())

    def hook(self, payload, env=None, strict=False):
        out, err = io.StringIO(), io.StringIO()
        text = payload if isinstance(payload, str) else json.dumps(payload)
        code = pf.run_hook(text, env=env or {}, strict=strict, out=out, err=err)
        return code, out.getvalue(), err.getvalue()

    def claude(self, command, cwd, **kw):
        return self.hook({'session_id': 's', 'hook_event_name': 'PreToolUse', 'tool_name': 'Bash', 'cwd': cwd,
                          'tool_input': {'command': command, 'description': 'run'}}, **kw)

    def cursor(self, command, cwd, **kw):
        code, out, err = self.hook({'hook_event_name': 'beforeShellExecution', 'conversation_id': 'c',
                                    'command': command, 'cwd': cwd, 'workspace_roots': [cwd]}, **kw)
        return code, (json.loads(out) if out.strip() else None), err

    # -- command classification
    def test_submit_commands_are_recognised(self):
        for cmd in SUBMIT_COMMANDS:
            with self.subTest(command=cmd):
                self.assertIsNotNone(pf.submit_command(cmd, '/tmp'))

    def test_safe_commands_are_not_recognised(self):
        for cmd in SAFE_COMMANDS:
            with self.subTest(command=cmd):
                self.assertIsNone(pf.submit_command(cmd, '/tmp'))

    def test_cd_prefix_selects_the_project(self):
        reason, where = pf.submit_command('cd apps/mobile && eas submit', '/work')
        self.assertEqual((reason, where), ('eas submit', '/work/apps/mobile'))
        self.assertEqual(pf.submit_command('cd /abs/app; fastlane deliver', '/work')[1], '/abs/app')

    # -- Claude Code
    def test_claude_safe_commands_allow_on_buggy_app(self):
        for cmd in SAFE_COMMANDS:
            with self.subTest(command=cmd):
                self.assertEqual(self.claude(cmd, self.buggy), (0, '', ''))

    def test_claude_submit_commands_block_buggy_app(self):
        for cmd in SUBMIT_COMMANDS:
            with self.subTest(command=cmd):
                code, out, err = self.claude(cmd, self.buggy)
                self.assertEqual((code, out), (2, ''))
                self.assertIn('IOS-PLIST-001', err)
                self.assertIn('Demo/Cam.swift:2', err)
                self.assertIn('STRINGER_PREFLIGHT_OK=1', err)

    def test_claude_submit_commands_allow_clean_app(self):
        for cmd in SUBMIT_COMMANDS:
            with self.subTest(command=cmd):
                self.assertEqual(self.claude(cmd, self.clean), (0, '', ''))

    def test_claude_override_env_allows(self):
        self.assertEqual(self.claude('eas submit', self.buggy, env={'STRINGER_PREFLIGHT_OK': '1'}), (0, '', ''))
        self.assertEqual(self.claude('STRINGER_PREFLIGHT_OK=1 eas submit', self.buggy), (0, '', ''))
        self.assertEqual(self.claude('eas submit', self.buggy, env={'STRINGER_PREFLIGHT_OK': '0'})[0], 2)

    def test_claude_non_bash_tools_are_ignored(self):
        code, out, err = self.hook({'hook_event_name': 'PreToolUse', 'tool_name': 'Write', 'cwd': self.buggy,
                                    'tool_input': {'file_path': 'x', 'content': 'eas submit', 'command': 'eas submit'}})
        self.assertEqual((code, out, err), (0, '', ''))

    def test_claude_high_findings_do_not_block_unless_strict(self):
        root = self.project(swift_app(HIGH_ONLY))
        self.assertEqual(self.claude('fastlane deliver', root)[0], 0)
        code, _, err = self.claude('fastlane deliver', root, strict=True)
        self.assertEqual(code, 2)
        self.assertIn('IOS-BUILD-005', err)

    def test_claude_cd_into_project(self):
        parent = os.path.dirname(self.buggy)
        cmd = 'cd %s && eas submit' % os.path.basename(self.buggy)
        self.assertEqual(self.claude(cmd, parent)[0], 2)
        self.assertEqual(self.claude('cd %s && eas submit' % os.path.basename(self.clean), parent)[0], 0)

    def test_claude_run_from_ios_subfolder_scans_the_whole_app(self):
        root = self.project(rn_app({'src/Scan.tsx': "import { Camera } from 'react-native-vision-camera';\n"}))
        code, _, err = self.claude('fastlane ios release', os.path.join(root, 'ios'))
        self.assertEqual(code, 2)
        self.assertIn('src/Scan.tsx', err)
        self.assertEqual(self.claude('cd ios && fastlane ios release', root)[0], 2)

    def test_claude_ignore_config_is_honoured(self):
        files = swift_app(BUGGY)
        files['.stringers-preflight.json'] = json.dumps({'ignore_rules': ['IOS-PLIST-001']})
        self.assertEqual(self.claude('eas submit', self.project(files)), (0, '', ''))

    # -- Cursor
    def test_cursor_safe_commands_allow_on_buggy_app(self):
        for cmd in SAFE_COMMANDS:
            with self.subTest(command=cmd):
                self.assertEqual(self.cursor(cmd, self.buggy), (0, {'permission': 'allow'}, ''))

    def test_cursor_submit_commands_deny_buggy_app(self):
        for cmd in SUBMIT_COMMANDS:
            with self.subTest(command=cmd):
                code, out, err = self.cursor(cmd, self.buggy)
                self.assertEqual((code, err), (0, ''))
                self.assertEqual(out['permission'], 'deny')
                self.assertIn('blocked', out['user_message'])
                self.assertIn('IOS-PLIST-001', out['agent_message'])
                self.assertIn('Demo/Cam.swift:2', out['agent_message'])

    def test_cursor_submit_commands_allow_clean_app(self):
        for cmd in SUBMIT_COMMANDS:
            with self.subTest(command=cmd):
                self.assertEqual(self.cursor(cmd, self.clean), (0, {'permission': 'allow'}, ''))

    def test_cursor_override_env_allows(self):
        self.assertEqual(self.cursor('eas submit', self.buggy, env={'STRINGER_PREFLIGHT_OK': '1'}),
                         (0, {'permission': 'allow'}, ''))

    def test_cursor_payload_without_event_name(self):
        code, out, _ = self.hook({'command': 'flutter build ipa', 'cwd': self.buggy})
        self.assertEqual((code, json.loads(out)['permission']), (0, 'deny'))

    def test_cursor_workspace_root_fallback(self):
        code, out, _ = self.hook({'hook_event_name': 'beforeShellExecution', 'command': 'eas submit',
                                  'cwd': '', 'workspace_roots': [self.buggy]})
        self.assertEqual(json.loads(out)['permission'], 'deny')

    # -- robustness
    def test_garbage_input_fails_open(self):
        for text in ('', 'not json', '[]', '{"tool_name": "Bash"}', '{"tool_name": "Bash", "tool_input": {"command": 7}}'):
            with self.subTest(stdin=text):
                self.assertEqual(self.hook(text)[0], 0)

    def test_broken_project_config_fails_open(self):
        files = swift_app(BUGGY)
        files['.stringers-preflight.json'] = '{broken'
        code, out, err = self.claude('eas submit', self.project(files))
        self.assertEqual((code, out), (0, ''))
        self.assertIn('scan failed', err)

    # -- end to end through the real executable
    def run_cli_hook(self, payload, env=None, cwd=None):
        full_env = dict(os.environ)
        full_env.pop('STRINGER_PREFLIGHT_OK', None)
        full_env.update(env or {})
        p = subprocess.run([sys.executable, '-B', CLI, '--hook'], input=json.dumps(payload), capture_output=True,
                           text=True, env=full_env, cwd=cwd, timeout=30)
        return p.returncode, p.stdout, p.stderr

    def test_e2e_claude_block_allow_and_override(self):
        payload = {'hook_event_name': 'PreToolUse', 'tool_name': 'Bash', 'cwd': self.buggy,
                   'tool_input': {'command': 'eas submit --platform ios'}}
        code, out, err = self.run_cli_hook(payload)
        self.assertEqual((code, out), (2, ''))
        self.assertIn('IOS-PLIST-001', err)
        self.assertEqual(self.run_cli_hook(payload, env={'STRINGER_PREFLIGHT_OK': '1'}), (0, '', ''))
        payload['tool_input']['command'] = 'git status'
        self.assertEqual(self.run_cli_hook(payload), (0, '', ''))
        payload['tool_input']['command'] = 'eas submit'
        payload['cwd'] = self.clean
        self.assertEqual(self.run_cli_hook(payload), (0, '', ''))

    def test_e2e_claude_uses_process_cwd_when_payload_has_none(self):
        payload = {'tool_name': 'Bash', 'tool_input': {'command': 'fastlane deliver'}}
        self.assertEqual(self.run_cli_hook(payload, cwd=self.buggy)[0], 2)
        self.assertEqual(self.run_cli_hook(payload, cwd=self.clean)[0], 0)

    def test_e2e_cursor_deny_and_allow(self):
        payload = {'hook_event_name': 'beforeShellExecution', 'command': 'xcodebuild -exportArchive -archivePath a',
                   'cwd': self.buggy}
        code, out, _ = self.run_cli_hook(payload)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)['permission'], 'deny')
        payload['command'] = 'xcodebuild test'
        self.assertEqual(self.run_cli_hook(payload)[:2], (0, '{"permission": "allow"}\n'))
        payload['command'] = 'xcodebuild -exportArchive -archivePath a'
        code, out, _ = self.run_cli_hook(payload, env={'STRINGER_PREFLIGHT_OK': '1'})
        self.assertEqual((code, json.loads(out)), (0, {'permission': 'allow'}))


# ----------------------------------------------------------------------------- scan speed and the pre-filter

LEAKY_JS = "export const BASE = 'http://api.leaky-host.io/v1';\nexport const T = 'Lorem ipsum dolor';\n"
LAUNCHLESS_PLIST = plist(CFBundleName='Demo', ITSAppUsesNonExemptEncryption=False)


class TestSpeed(PreflightCase):
    def test_minified_bundled_and_generated_files_are_not_read(self):
        skipped = ('src/vendor.min.js', 'src/chunk.min.mjs', 'src/main.bundle.js', 'lib/gen/strings_de.g.dart')
        base = self.scan(rn_app())
        r = self.scan(rn_app(dict((name, LEAKY_JS) for name in skipped)))
        self.clear(r)
        self.assertEqual(r.files_scanned, base.files_scanned)

    def test_same_content_in_a_normal_file_is_reported(self):
        r = self.scan(rn_app({'src/config.js': LEAKY_JS}))
        self.flagged(r, 'IOS-BUILD-005', 'src/config.js', 1)
        self.flagged(r, 'IOS-BUILD-003', 'src/config.js', 2)

    def test_file_over_500k_is_not_read(self):
        self.assertEqual(pf.MAX_FILE_BYTES, 500000)
        padding = '// padding line that makes this file large\n' * 12000
        self.assertGreater(len(padding), pf.MAX_FILE_BYTES)
        self.clear(self.scan(rn_app({'src/data.js': LEAKY_JS + padding})))
        r = self.scan(rn_app({'src/data.js': LEAKY_JS + padding[:400000]}))
        self.flagged(r, 'IOS-BUILD-005', 'src/data.js', 1)

    def test_large_project_file_is_still_read(self):
        # project.pbxproj grows with the app; it stays readable past the source-file limit
        pbx = ('// !$*UTF8*$!\n' + '/* build file reference */\n' * 22000 +
               'INFOPLIST_KEY_UILaunchScreen_Generation = YES;\n')
        self.assertGreater(len(pbx), pf.MAX_FILE_BYTES)
        r = self.scan(swift_app({'Demo.xcodeproj/project.pbxproj': pbx, 'Demo/Info.plist': LAUNCHLESS_PLIST}))
        self.quiet(r, 'IOS-PLIST-009')

    def test_long_line_code_file_is_treated_as_minified(self):
        minified = LEAKY_JS + ('var a=1;' * 100 + '\n') * 40
        self.assertGreater(len(minified), pf.MINIFIED_MIN_BYTES)
        self.clear(self.scan(rn_app({'src/app.compiled.js': minified})))

    def test_long_file_with_normal_lines_is_still_read(self):
        normal = LEAKY_JS + 'export const value = 1;\n' * 2000
        self.assertGreater(len(normal), pf.MINIFIED_MIN_BYTES)
        self.flagged(self.scan(rn_app({'src/big.js': normal})), 'IOS-BUILD-005', 'src/big.js', 1)

    def test_short_file_with_one_long_line_is_still_read(self):
        short = "export const BASE = 'http://api.leaky-host.io/v1'; " + 'var a=1;' * 200 + '\n'
        self.assertLess(len(short), pf.MINIFIED_MIN_BYTES)
        self.flagged(self.scan(rn_app({'src/one-line.js': short})), 'IOS-BUILD-005', 'src/one-line.js', 1)

    def test_large_translation_table_is_skipped_but_a_small_one_is_read(self):
        table = 'export default {\n' + ''.join('  "Key %d": "Lorem ipsum %d",\n' % (i, i) for i in range(900)) + '};\n'
        self.assertGreater(len(table), pf.MINIFIED_MIN_BYTES)
        self.clear(self.scan(rn_app({'src/locales/de.js': table})))
        self.flagged(self.scan(rn_app({'src/strings/de.js': table})), 'IOS-BUILD-003')
        small = 'export default {\n  "Body": "Lorem ipsum",\n};\n'
        self.flagged(self.scan(rn_app({'src/locales/de.js': small})), 'IOS-BUILD-003', 'src/locales/de.js', 2)

    def test_json_report_has_file_count_and_elapsed_time(self):
        d = self.scan(swift_app()).to_dict()
        self.assertIs(type(d['files_scanned']), int)
        self.assertIs(type(d['elapsed_ms']), int)
        self.assertEqual(d['files_scanned'], 3)
        self.assertEqual(d['summary']['files_scanned'], 3)
        self.assertGreaterEqual(d['elapsed_ms'], 0)

    def test_text_report_shows_file_count_and_elapsed_time(self):
        report = self.scan(swift_app())
        self.assertRegex(pf.format_text(report), r'(?m)^Scanned 3 files in \d+ms$')
        report.files_scanned, report.elapsed_ms = 1, 85
        self.assertIn('\nScanned 1 file in 85ms\n', pf.format_text(report))

    def test_cli_json_carries_file_count_and_elapsed_time(self):
        p = subprocess.run([sys.executable, '-B', CLI, self.project(swift_app()), '--json'],
                           capture_output=True, text=True, timeout=30)
        d = json.loads(p.stdout)
        self.assertEqual(d['files_scanned'], 3)
        self.assertIsInstance(d['elapsed_ms'], int)

    def test_many_file_project_scans_fast(self):
        files = {}
        for i in range(400):
            files['src/screens/Screen%d.tsx' % i] = (
                "import { Text, View } from 'react-native';\n\n// Screen %d of the settings stack\n"
                "export function Screen%d({ title, status }) {\n  const state = useStore();\n"
                "  return <View><Text>{title}{status}</Text></View>;\n}\n" % (i, i)) * 4
        files['src/screens/Screen399.tsx'] += "export const BASE = 'http://api.leaky-host.io/v1';\n"
        r = self.scan(rn_app(files))
        self.assertEqual(r.rule_ids(), ['IOS-BUILD-005'])
        self.assertGreater(r.files_scanned, 400)
        self.assertLess(r.elapsed_ms, 2000)


class TestPrefilter(PreflightCase):
    def test_every_signal_has_a_gate_on_this_python(self):
        # a signal without a gate still works, but its regex then runs on every file
        missing = [name for name, _, _, gate in pf._signals() if not gate]
        self.assertEqual(missing, [])

    def test_gate_literals_never_hold_whitespace_inside(self):
        # the gate reads raw text; this is what makes it safe against comment blanking
        for name, _, _, gate in pf._signals():
            for conj in gate:
                for word, lit in conj:
                    self.assertTrue(word or lit, name)
                    self.assertNotRegex((word or '').strip(' '), r'\s', name)
                    self.assertNotRegex(lit or '', r'\s', name)

    def test_gate_never_rejects_a_text_its_pattern_matches(self):
        samples = [
            'UserDefaults.standard.set(1, forKey: "k")', '@AppStorage("k") var k = 1', 'let n = stat (path, &info)',
            'lstat(path, &info)', 'statfs(path, &fs)', 'ProcessInfo.processInfo.systemUptime',
            'import AppsFlyerLib', 'import Adjust', 'Branch.getInstance().initSession()', 'ALSdk.shared()',
            'AVCaptureDevice.default(for: .video)', 'picker.sourceType = .camera', 'PHPhotoLibrary.shared()',
            'CLLocationManager()', 'LAContext()', 'let w = UIWebView()', 'GIDSignIn.sharedInstance',
            'Auth.auth().createUser(withEmail: e, password: p)', 'await supabase.auth.signUp ({ email })',
            'signUp(email)', 'fetch("https://api.openai.com/v1/chat/completions")', 'await createPost(draft)',
            'addComment(text)', 'try await product.purchase()', 'Purchases.shared.getOfferings()',
            'import Stripe', "import { x } from '@stripe/stripe-react-native'", 'PayPal checkout',
            'let u = "http://localhost:8080"', 'ws://127.0.0.1:1', 'abc.ngrok-free.app', 'connect("10.0.2.2:8000")',
            FAKE_OPENAI, FAKE_ANTHROPIC, FAKE_STRIPE, FAKE_GITHUB, FAKE_SLACK, 'Lorem  Ipsum', 'LOREM IPSUM',
            'let skipLogin = true', 'BYPASS_PAYWALL = 1', 'debugBypass()', 'NSSelectorFromString("_private")',
            'Selector(("_hidden"))', 'UIApplication.shared.suspend()', 'http://plain.example-host.io',
            'signInWithApple()', 'signIn (user)', 'logIn(user)', 'login(user)', 'LoginViewController()',
            'Delete Account', 'user?.delete()', 'restorePurchases()', 'AppStore.sync()', 'ai_consent', 'AI-Consent',
            'shared with OpenAI', 'sent to Anthropic', 'third-party AI', 'Terms of Service', 'terms-of-use', 'EULA',
            'Privacy Policy', '/privacy', 'reportUser(id)', 'block_user', 'flagContent', 'ATTrackingManager',
            'import StoreKit', "import 'package:in_app_purchase/in_app_purchase.dart';", 'SharedPreferences.getInstance()',
            'CNContactStore()', 'CBCentralManager()', 'HKHealthStore()', 'EKEventStore()', 'SFSpeechRecognizer()',
            'activeInputModes', 'volumeAvailableCapacityForImportantUsage', 'SubscriptionStoreView(groupID: g)',
            'Lſpsum lorem ıpsum', 'Privacy Polıcy', 'ſkipLogin',
        ]
        matched = set()
        for name, rx, _, gate in pf._signals():
            for text in samples:
                if rx.search(text):
                    matched.add(name)
                    low = text.lower().replace('ſ', 's').replace('ı', 'i')
                    self.assertTrue(pf.gate_passes(gate, pf.vocabulary(low), low), '%s rejected %r' % (name, text))
        self.assertGreaterEqual(len(matched), 36, sorted(set(n for n, _, _ in pf.SIGNALS) - matched))

    def test_whole_word_gates_reject_lookalike_words(self):
        gates = dict((name, gate) for name, _, _, gate in pf._signals())

        def passes(name, text):
            low = text.lower()
            return pf.gate_passes(gates[name], pf.vocabulary(low), low)

        self.assertFalse(passes('rr_FileTimestamp_c', 'static let status = state.statistics'))
        self.assertTrue(passes('rr_FileTimestamp_c', 'if lstat(path, &info) == 0 {}'))
        self.assertFalse(passes('ext_payment', 'let stripes = zebra.striped'))
        self.assertTrue(passes('ext_payment', 'import Stripe'))
        self.assertFalse(passes('http_url', 'let u = "https://api.demo.app"'))
        self.assertTrue(passes('http_url', 'let u = "http://api.demo.app"'))

    def _all_findings(self, files, metadata=None):
        return [(f['rule_id'], f['file'], f['line'], f['detail']) for f in self.scan(files, metadata).findings]

    def test_findings_are_identical_with_and_without_the_gate(self):
        projects = [
            swift_app(BUGGY), swift_app(HIGH_ONLY), swift_app(WARN_ONLY), swift_app(),
            swift_app({'Demo/A.swift': '// UserDefaults.standard\n/* http://api.leaky-host.io */\nlet a = 1\n'
                                       '#if DEBUG\nlet b = "http://localhost:1"\n#endif\n'
                                       'let c = "http://api.leaky-host.io" // real one on line 7\n'
                                       '#Preview {\n    Text("Lorem ipsum")\n}\nlet d = UserDefaults.standard\n'}),
            rn_app({'src/a.ts': "const A = __DEV__ ? 'http://localhost:3000' : 'http://api.leaky-host.io';\n"
                                "import AsyncStorage from '@react-native-async-storage/async-storage';\n"
                                "export const skipLogin = true;\nawait supabase.auth.signUp({ email });\n"},
                   deps={'react-native-iap': '^12.0.0', '@stripe/stripe-react-native': '^0.38.0'}),
            expo_app({'src/ai.ts': "fetch('https://api.openai.com/v1/chat/completions');\n"},
                     plugins=['expo-camera']),
            flutter_app({'lib/a.dart': "import 'package:geolocator/geolocator.dart';\n"
                                       "final base = kDebugMode ? 'http://10.0.2.2:1' : 'http://api.leaky-host.io';\n"},
                        deps=('geolocator', 'in_app_purchase', 'shared_preferences')),
        ]
        self.addCleanup(setattr, pf, 'USE_GATES', True)
        total = 0
        for files in projects:
            pf.USE_GATES = True
            gated = self._all_findings(files)
            pf.USE_GATES = False
            self.assertEqual(gated, self._all_findings(files))
            total += len(gated)
        self.assertGreater(total, 15)

    def test_file_without_any_signal_is_never_tokenized(self):
        calls = []
        original = pf.production_text
        self.addCleanup(setattr, pf, 'production_text', original)
        pf.production_text = lambda raw, ext: calls.append(ext) or original(raw, ext)
        self.clear(self.scan(swift_app({'Demo/Plain.swift': 'struct Plain {\n    let title: String // static state\n}\n'})))
        self.assertEqual(calls, [])
        self.flagged(self.scan(swift_app({'Demo/API.swift': 'let base = "http://api.leaky-host.io"\n'})), 'IOS-BUILD-005')
        self.assertEqual(calls, ['.swift'])

    def test_gate_hit_inside_a_comment_still_reports_nothing(self):
        self.clear(self.scan(swift_app({'Demo/A.swift': '// let base = "http://api.leaky-host.io"\n'
                                                        '/* UIWebView, Lorem ipsum, skipLogin */\nlet a = 1\n'})))

    def test_line_numbers_survive_the_gate(self):
        src = '/* header\n   http://api.old-host.io\n*/\n\n// note\nlet base = "http://api.leaky-host.io"\n'
        hits = self.flagged(self.scan(swift_app({'Demo/API.swift': src})), 'IOS-BUILD-005', 'Demo/API.swift', 6)
        self.assertEqual(len(hits), 1)

    def test_project_wide_signal_keeps_its_first_location(self):
        r = self.scan(swift_app({'Demo/A.swift': 'let a = UserDefaults.standard\n',
                                 'Demo/B.swift': '\nlet b = UserDefaults.standard\n'}))
        hits = self.flagged(r, 'IOS-PRIV-001', 'Demo/A.swift', 1)
        self.assertEqual(len(hits), 1)

    def test_camera_picker_is_matched_across_files(self):
        # "first hit in the project" must not swallow the per-file pairing of picker + .camera
        r = self.scan(swift_app({'Demo/A.swift': 'let p = UIImagePickerController()\np.sourceType = .photoLibrary\n',
                                 'Demo/B.swift': 'let q = UIImagePickerController()\nq.sourceType = .camera\n'}))
        self.flagged(r, 'IOS-PLIST-001', 'Demo/B.swift', 1)


# ----------------------------------------------------------------------------- false positives found in real apps

class TestRealWorldFalsePositives(PreflightCase):
    # --- Swiftfin: fastlane/swift/Fastlane.swift is release tooling, not the app
    def test_fastlane_and_tooling_dirs_are_not_client_code(self):
        tooling = 'func deliver(precheckIncludeInAppPurchases: Bool) {\n' \
                  '    let arg = RubyCommand.Argument(name: "precheck_include_in_app_purchases")\n' \
                  '    let base = "http://api.leaky-host.io"\n    let d = UserDefaults.standard\n}\n'
        files = {'fastlane/swift/Fastlane.swift': tooling}
        for top in ('tools', 'ci', 'examples', 'example', 'demo', 'demos', 'website'):
            self.assertIn(top, pf.NON_CLIENT_TOP_DIRS)
            files[top + '/Sample.swift'] = tooling
        self.assertIn('fastlane', pf.NON_CLIENT_TOP_DIRS)
        base = self.scan(swift_app())
        r = self.scan(swift_app(files))
        self.clear(r)
        self.assertEqual(r.files_scanned, base.files_scanned)

    def test_same_dir_names_below_the_top_level_are_still_scanned(self):
        r = self.scan(swift_app({'Demo/Tools/Net.swift': 'let base = "http://api.leaky-host.io"\n',
                                 'Demo/Demo/Net.swift': 'let other = "http://cdn.leaky-host.io"\n'}))
        self.flagged(r, 'IOS-BUILD-005', 'Demo/Tools/Net.swift', 1)
        self.flagged(r, 'IOS-BUILD-005', 'Demo/Demo/Net.swift', 1)

    def test_fastlane_metadata_is_still_audited(self):
        r = self.scan(swift_app(meta_files('fastlane/metadata/en-US/', name='A' * 31)))
        hits = self.flagged(r, 'IOS-META-001', 'fastlane/metadata/en-US/name.txt')
        self.assertIn('31 characters', hits[0]['detail'])
        self.clear(self.scan(swift_app(meta_files('fastlane/metadata/en-US/'))))

    # --- Swiftfin: Dart package names are ordinary identifiers in other languages
    def test_dart_package_names_do_not_match_in_swift_objc_or_js(self):
        self.assertEqual(len(pf.DART_ONLY_NAMES), 17)
        body = ''.join('let v%d = "%s"\n' % (i, n) for i, n in enumerate(sorted(pf.DART_ONLY_NAMES)))
        js = ''.join("export const v%d = '%s';\n" % (i, n) for i, n in enumerate(sorted(pf.DART_ONLY_NAMES)))
        objc = ''.join('NSString *v%d = @"%s";\n' % (i, n) for i, n in enumerate(sorted(pf.DART_ONLY_NAMES)))
        self.clear(self.scan(swift_app({'Demo/Names.swift': body, 'Demo/Names.m': objc})))
        self.clear(self.scan(rn_app({'src/names.ts': js, 'src/names.js': js})))

    def test_swift_identifier_containing_in_app_purchase_is_not_a_purchase_flow(self):
        r = self.scan(swift_app({'Demo/Args.swift': 'let arg = Argument(name: "precheck_include_in_app_purchases")\n'}))
        self.quiet(r, 'IOS-IAP-001')
        self.clear(r)

    def test_dart_only_name_does_not_hide_a_later_real_signal(self):
        r = self.scan(swift_app({'Demo/Store.swift': 'let key = "in_app_purchase"\nlet q = SKPaymentQueue.default()\n'}))
        self.flagged(r, 'IOS-IAP-001', 'Demo/Store.swift', 2)

    def test_dart_package_names_still_match_in_dart_and_pubspec(self):
        r = self.scan(flutter_app({'lib/shop.dart': "import 'package:in_app_purchase/in_app_purchase.dart';\n"
                                                    "import 'package:geolocator/geolocator.dart';\n"}))
        self.flagged(r, 'IOS-IAP-001', 'lib/shop.dart', 1)
        self.flagged(r, 'IOS-PLIST-003', 'lib/shop.dart', 2)
        r = self.scan(flutter_app(deps=('geolocator', 'local_auth', 'shared_preferences', 'google_mobile_ads')))
        self.flagged(r, 'IOS-PLIST-003', 'pubspec.yaml')
        self.flagged(r, 'IOS-PLIST-004', 'pubspec.yaml')
        self.flagged(r, 'IOS-PRIV-001', 'pubspec.yaml')
        self.flagged(r, 'IOS-PRIV-003', 'pubspec.yaml')

    # --- IceCubesApp: launch screen generated from a quoted, sdk-conditional build setting
    def test_quoted_conditional_launch_screen_build_setting(self):
        pbx = ('// !$*UTF8*$!\nbuildSettings = {\n'
               '\t"INFOPLIST_KEY_UILaunchScreen_Generation[sdk=iphoneos*]" = YES;\n'
               '\t"INFOPLIST_KEY_UILaunchScreen_Generation[sdk=iphonesimulator*]" = YES;\n};\n')
        r = self.scan(swift_app({'Demo.xcodeproj/project.pbxproj': pbx, 'Demo/Info.plist': LAUNCHLESS_PLIST}))
        self.quiet(r, 'IOS-PLIST-009')
        self.clear(r)

    def test_plain_launch_screen_generation_build_setting(self):
        pbx = '// !$*UTF8*$!\nbuildSettings = {\n\tINFOPLIST_KEY_UILaunchScreen_Generation = YES;\n};\n'
        self.clear(self.scan(swift_app({'Demo.xcodeproj/project.pbxproj': pbx, 'Demo/Info.plist': LAUNCHLESS_PLIST})))

    def test_launch_screen_generation_set_to_no_does_not_count(self):
        pbx = '// !$*UTF8*$!\nbuildSettings = {\n\t"INFOPLIST_KEY_UILaunchScreen_Generation[sdk=iphoneos*]" = NO;\n};\n'
        r = self.scan(swift_app({'Demo.xcodeproj/project.pbxproj': pbx, 'Demo/Info.plist': LAUNCHLESS_PLIST}))
        self.flagged(r, 'IOS-PLIST-009', 'Demo/Info.plist', 1)

    def test_no_launch_screen_anywhere_is_still_reported(self):
        r = self.scan(swift_app({'Demo/Info.plist': LAUNCHLESS_PLIST}))
        self.flagged(r, 'IOS-PLIST-009', 'Demo/Info.plist', 1)

    def test_quoted_conditional_usage_description_build_setting(self):
        pbx = ('// !$*UTF8*$!\nbuildSettings = {\n'
               '\t"INFOPLIST_KEY_NSCameraUsageDescription[sdk=iphoneos*]" = "%s";\n};\n' % CAMERA_TEXT)
        cam = {'Demo/Cam.swift': 'import AVFoundation\nlet d = AVCaptureDevice.default(for: .video)\n'}
        self.flagged(self.scan(swift_app(cam)), 'IOS-PLIST-001', 'Demo/Cam.swift', 2)
        r = self.scan(swift_app(dict(cam, **{'Demo.xcodeproj/project.pbxproj': pbx})))
        self.quiet(r, 'IOS-PLIST-001')

    # --- NetNewsWire: feed parsers compare namespace URIs, they never fetch them
    NAMESPACE_URLS = (
        'http://search.yahoo.com/mrss/', 'http://www.itunes.com/dtds/podcast-1.0.dtd', 'http://itunes.com/x',
        'http://www.rssboard.org/media-rss', 'http://rssboard.org/media-rss', 'http://a9.com/-/spec/opensearch/1.1/',
        'http://wellformedweb.org/CommentAPI/', 'http://backend.userland.com/creativeCommonsRssModule',
        'http://web.resource.org/cc/', 'http://creativecommons.org/ns#', 'http://dublincore.org/documents/dcmi-terms/',
        'http://xmlns.com/foaf/0.1/', 'http://ogp.me/ns#', 'http://schema.org/', 'http://www.sitemaps.org/schemas/sitemap/0.9',
        'http://sitemaps.org/schemas/sitemap/0.9', 'http://www.w3.org/2005/Atom', 'http://purl.org/dc/elements/1.1/')

    def test_rss_and_atom_namespace_hosts_are_not_insecure_urls(self):
        src = 'public enum URI {\n' + ''.join(
            '    public static let ns%d = "%s"\n' % (i, u) for i, u in enumerate(self.NAMESPACE_URLS)) + '}\n'
        r = self.scan(swift_app({'Demo/Feed/URI.swift': src}))
        self.quiet(r, 'IOS-BUILD-005')
        self.clear(r)

    def test_namespace_hosts_are_matched_whole(self):
        r = self.scan(swift_app({'Demo/API.swift': 'let a = "http://schema.org.leaky-host.io/v1"\n'
                                                   'let b = "http://notitunes.com/feed"\n'}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-005')], [1, 2])

    def test_xmlns_line_is_not_an_insecure_url(self):
        r = self.scan(rn_app({'src/svg.tsx': 'export const Icon = () => <svg xmlns="http://ns.leaky-host.io/svg" />;\n',
                              'src/feed.ts': "const XMLNS_MEDIA = 'http://ns.leaky-host.io/media';\n"}))
        self.clear(r)

    def test_xml_namespace_definition_is_not_an_insecure_url(self):
        r = self.scan(swift_app({
            'Demo/Feed/XMLNamespace.swift': 'public enum URI {\n    static let custom = "http://ns.leaky-host.io/feed"\n}\n',
            'Demo/Feed/Parser.swift': 'let ns = XMLNamespace(prefix: "x", uri: "http://ns.leaky-host.io/x")\n'}))
        self.clear(r)

    def test_plain_http_url_next_to_namespace_code_is_still_reported(self):
        r = self.scan(swift_app({'Demo/Feed/Parser.swift': 'let ns = XMLNamespace(prefix: "x", uri: "http://ns.leaky-host.io/x")\n'
                                                           'let feed = "http://feeds.leaky-host.io/rss"\n'}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-005', 'Demo/Feed/Parser.swift')], [2])

    # --- immich: a LAN address shown as a text field hint is an example, not an endpoint
    def test_private_ip_on_a_hint_or_placeholder_line_is_not_reported(self):
        self.clear(self.scan(flutter_app({'lib/login.dart': "final field = TextField(\n"
                                                            "  decoration: InputDecoration(hintText: 'http://192.168.1.10:2283'),\n);\n"})))
        self.clear(self.scan(rn_app({'src/Server.tsx': 'export const F = () => <TextInput placeholder="http://10.0.0.5:8096" />;\n'})))
        self.clear(self.scan(swift_app({'Demo/Server.swift': 'let example = "http://192.168.0.2:8096"\n'
                                                             'TextField("Server", text: $url, prompt: Text("http://10.1.2.3"))\n'})))

    def test_private_ip_outside_a_hint_line_is_still_reported(self):
        r = self.scan(flutter_app({'lib/api.dart': "final server = 'http://192.168.1.10:2283/api';\n"
                                                   "final other = 'http://10.1.15.216:2283/api';\n"}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-005', 'lib/api.dart')], [1, 2])

    def test_public_host_on_a_hint_line_is_still_reported(self):
        r = self.scan(rn_app({'src/Server.tsx': 'export const F = () => <TextInput placeholder="http://api.leaky-host.io" />;\n'
                                                'export const G = () => <TextInput placeholder="http://192.169.1.1" />;\n'
                                                'export const H = () => <TextInput placeholder="http://110.1.2.3" />;\n'}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-005', 'src/Server.tsx')], [1, 2, 3])

    # --- Bluesky / openGym: __e2e__, *.e2e.tsx and dev-env/ are non-client or test harness
    def test_e2e_dirs_and_files_are_ignored(self):
        r = self.scan(rn_app({
            '__e2e__/setupServer.js': "const u = 'http://localhost:3000';\n",
            'dev-env/test-pds.ts': "const u = 'http://localhost:2583';\n",
            'src/view/TestCtrls.e2e.tsx': "const u = 'http://localhost:8100';\n",
        }))
        self.clear(r)

    # --- nested scripts/ folders are build tooling at any depth
    def test_scripts_dir_is_ignored_at_any_depth(self):
        self.assertIn('scripts', pf.NON_CLIENT_ANY_DEPTH_DIRS)
        tooling = "const u = 'http://localhost:9222';\nconst k = '%s';\n" % FAKE_OPENAI
        base = self.scan(rn_app())
        r = self.scan(rn_app({'scripts/dev.mjs': tooling,
                              'frontend/scripts/pdf/chrome-pdf.mjs': tooling,
                              'src/app/scripts/seed.ts': tooling}))
        self.clear(r)
        self.assertEqual(r.files_scanned, base.files_scanned)

    def test_scripts_lookalike_dirs_and_files_are_still_scanned(self):
        r = self.scan(rn_app({'frontend/scripting/api.ts': "const u = 'http://localhost:3000';\n",
                              'src/scripts.ts': "const u = 'http://localhost:3001';\n",
                              'src/Scripts/api.ts': "const u = 'http://localhost:3002';\n"}))
        self.assertEqual(sorted(f['file'] for f in self.flagged(r, 'IOS-BUILD-001')),
                         ['frontend/scripting/api.ts', 'src/Scripts/api.ts', 'src/scripts.ts'])

    # --- IOS-BUILD-001: loopback URLs that are shown, compared or logged are not request targets
    def test_build001_trap_loopback_in_ui_hint_or_inline_help(self):
        self.clear(self.scan(rn_app({'src/Server.tsx':
            'export const A = () => <TextInput placeholder="http://localhost:11434" />;\n'
            "export const B = () => <TextInput placeholder={'http://127.0.0.1:8080/v1'} />;\n"
            'export const C = () => <TextField helperText="e.g. http://localhost:3000" />;\n'
            'export const D = () => <p>Run the server at <code>http://localhost:8080</code> first.</p>;\n'
            "export const E = () => <code className=\"x\">{'localhost:5173'}</code>;\n"
            "export const F = { placeholder: 'ws://localhost:9000' };\n"})))
        self.clear(self.scan(flutter_app({'lib/login.dart':
            "final field = TextField(\n"
            "  decoration: InputDecoration(hintText: 'http://localhost:8096', helperText: 'like http://127.0.0.1:1'),\n);\n"})))

    def test_build001_hint_line_with_a_real_endpoint_is_still_reported(self):
        r = self.scan(rn_app({'src/Server.tsx':
            'export const A = () => <TextInput placeholder="Server" defaultValue="http://localhost:3000" />;\n'
            "export const B = { placeholder: hint, url: 'http://localhost:3001' };\n"
            'export const C = () => <TextInput placeholder="https://abc123.ngrok.io" />;\n'
            "export const D = () => <code>docs</code>; fetch('http://127.0.0.1:8080');\n"}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-001', 'src/Server.tsx')], [1, 2, 3, 4])

    def test_build001_trap_runtime_host_or_origin_check(self):
        self.clear(self.scan(rn_app({'src/env.ts':
            "export const isLocal = window.location.host === 'localhost:3000';\n"
            "export const isLoop = location.origin === 'http://127.0.0.1:8080' || location.origin.startsWith('http://localhost');\n"
            "export const origin = window.location?.origin || 'https://localhost';\n"
            "export const other = globalThis.location?.origin ??\n"
            "  'http://localhost';\n"
            "export let api = 'https://api.demo.app';\n"
            "if (location.hostname === 'localhost') {\n"
            "  api = 'http://localhost:3000';\n"
            "}\n"})))

    def test_build001_host_check_does_not_cover_later_or_negated_lines(self):
        r = self.scan(rn_app({'src/env.ts':
            "const isLocal = location.hostname === 'localhost';\n"
            "const ready = true;\n"
            "export const api = 'http://localhost:3000';\n"
            "if (location.hostname !== 'localhost') {\n"
            "  connect('http://localhost:4000');\n"
            "}\n"
            "const origin = somewhere.origin || 'http://localhost:5000';\n"}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-001', 'src/env.ts')], [3, 5, 7])

    def test_build001_trap_log_line_printing_a_local_preview_url(self):
        self.clear(self.scan(rn_app({'src/preview.ts':
            "export function announce(port: number) {\n"
            "  console.log(`Preview: http://localhost:${port}`);\n"
            "  console.info('Listening on http://127.0.0.1:8080');\n"
            "  logger.debug('dev server at localhost:5173');\n"
            "}\n"})))
        self.clear(self.scan(swift_app({'Demo/Preview.swift':
            'func announce(port: Int) {\n    print("Serving on http://localhost:\\(port)")\n}\n'})))

    def test_build001_log_line_wrapping_a_real_request_is_still_reported(self):
        r = self.scan(rn_app({'src/api.ts':
            "console.log(await fetch('http://localhost:3000/status'));\n"
            "console.log('tunnel https://abc123.ngrok.io');\n"
            "const res = fetch('http://localhost:3000'); console.log(res);\n"}))
        self.assertEqual([f['line'] for f in self.flagged(r, 'IOS-BUILD-001', 'src/api.ts')], [1, 2, 3])

    def test_build001_real_hardcoded_client_endpoints_stay_critical(self):
        self.assertEqual(pf.RULES['IOS-BUILD-001'][0], 'CRITICAL')
        r = self.scan(rn_app({'src/api.ts': "export const load = () => fetch('http://localhost:3000');\n"
                                            "const API_URL = 'http://localhost:8000';\n"
                                            "const TUNNEL = 'https://abc123.ngrok-free.app/api';\n"}))
        hits = self.flagged(r, 'IOS-BUILD-001', 'src/api.ts')
        self.assertEqual([f['line'] for f in hits], [1, 2, 3])
        self.assertEqual(set(f['severity'] for f in hits), {'CRITICAL'})
        self.assertEqual(r.verdict(), 'BLOCKED')
        r = self.scan(swift_app({'Demo/API.swift': 'let base = URL(string: "http://127.0.0.1:8080")!\n'
                                                   'let hook = URL(string: "https://demo.ngrok.io/hook")!\n'}))
        hits = self.flagged(r, 'IOS-BUILD-001', 'Demo/API.swift')
        self.assertEqual([f['line'] for f in hits], [1, 2])
        self.assertEqual(set(f['severity'] for f in hits), {'CRITICAL'})

    # --- fastlane/metadata holding only Google Play files is not App Store metadata
    ANDROID_ONLY = {'fastlane/metadata/android/en-US/title.txt': 'Demo\n',
                    'fastlane/metadata/android/en-US/full_description.txt': 'Get it on Google Play.\n',
                    'fastlane/metadata/android/en-US/changelogs/12.txt': 'Fixes.\n'}

    def test_auto_discovered_android_only_fastlane_metadata_is_skipped(self):
        self.clear(self.scan(swift_app(dict(self.ANDROID_ONLY))))
        self.clear(self.scan(swift_app({'fastlane/metadata/README.md': 'empty\n'})))

    def test_explicit_metadata_dir_without_store_files_is_still_reported(self):
        r = self.scan(swift_app(dict(self.ANDROID_ONLY)), metadata='fastlane/metadata')
        hits = self.flagged_meta_missing(r)
        self.assertEqual(hits[0]['file'], 'fastlane/metadata')
        r = self.scan(swift_app({'meta/README.md': 'empty\n'}), metadata='meta')
        self.assertEqual(self.flagged_meta_missing(r)[0]['file'], 'meta')

    def flagged_meta_missing(self, report):
        hits = [f for f in report.findings if f['rule_id'] == 'IOS-META-001']
        self.assertEqual(len(hits), 1, report.rule_ids())
        self.assertEqual(hits[0]['title'], 'Store metadata not found')
        return hits

    def test_auto_discovered_ios_metadata_next_to_android_is_still_audited(self):
        files = swift_app(meta_files('fastlane/metadata/en-US/', name='A' * 31))
        files.update(self.ANDROID_ONLY)
        self.flagged(self.scan(files), 'IOS-META-001', 'fastlane/metadata/en-US/name.txt')



class BundledSkillCopyTest(unittest.TestCase):
    """The skill ships its own copy of the scanner so agents never download it; it must not drift."""

    BUNDLED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           'skills', 'stringers', 'scripts', 'stringer-preflight')

    def test_bundled_copy_exists_and_is_byte_identical_to_cli(self):
        self.assertTrue(os.path.isfile(self.BUNDLED),
                        'missing %s - run: cp -p cli/stringer-preflight skills/stringers/scripts/' % self.BUNDLED)
        with open(CLI, 'rb') as a, open(self.BUNDLED, 'rb') as b:
            self.assertEqual(a.read(), b.read(),
                             'skills/stringers/scripts/stringer-preflight drifted from cli/stringer-preflight - '
                             'run: cp -p cli/stringer-preflight skills/stringers/scripts/')

    def test_bundled_copy_is_executable(self):
        self.assertTrue(os.access(self.BUNDLED, os.X_OK))

    def test_skill_docs_never_tell_agents_to_download_the_scanner(self):
        root = os.path.dirname(os.path.dirname(self.BUNDLED))
        for dirpath, _dirs, names in os.walk(root):
            for name in names:
                if not name.endswith('.md'):
                    continue
                with open(os.path.join(dirpath, name), encoding='utf-8') as fh:
                    text = fh.read()
                self.assertNotIn('raw.githubusercontent.com', text, name)
                self.assertNotIn('chmod +x', text, name)


if __name__ == '__main__':
    unittest.main()
