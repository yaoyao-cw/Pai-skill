# Skills工具

管理、打磨、安装 agent skill 的工具型 skill。

## Skills

| 目录 | 用途 | 来源 |
| --- | --- | --- |
| `luban/` | 鲁班：把 Skill 打磨成可传播的公共资产 | [LearnPrompt/luban-skill](https://github.com/LearnPrompt/luban-skill) |
| `kitter/` | Kitter CLI：可复用 skill 库的添加/安装/生效集 | [what1f/kitter](https://github.com/what1f/kitter) |
| `stringers/` | Stringers 独立开发全流程 skill（找方向/设计/动效/付费墙/ASO/预检/广告；MIT；能力为上游自称，未运行验证） | [komako-workshop/stringers](https://github.com/komako-workshop/stringers) |
| `haiming-app-monetization/` | App 商业化：onboarding、付费墙、套餐；默认评估不改代码 | [HammingDev/haiming-app-monetization](https://github.com/HammingDev/haiming-app-monetization) |
| `browser-capture/` | 浏览器 CDP + Hook 抓包与逆向 skill / CLI（能力为上游自称，未作运行验证） | [duwqijlk/browser-capture](https://github.com/duwqijlk/browser-capture) |

## 安装

```bash
cp -R Skills工具/luban ~/.grok/skills/luban
cp -R Skills工具/kitter ~/.grok/skills/kitter
# Stringers 可安装 skill 子路径：
cp -R Skills工具/stringers/skills/stringers ~/.grok/skills/stringers
# 或官方：npx skills add komako-workshop/stringers
cp -R Skills工具/haiming-app-monetization ~/.grok/skills/haiming-app-monetization
cp -R Skills工具/browser-capture ~/.grok/skills/browser-capture
```
