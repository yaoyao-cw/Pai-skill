#!/usr/bin/env node
/**
 * explainer-video · mcp/server.mjs
 * Zero-dependency MCP Server + Antigravity MCP App ("Explainer Studio" side-pane UI).
 * Implements MCP JSON-RPC 2.0 over stdio + SEP-1865 `ui://` resource & `aux_pane` entrypoint.
 */

import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "../..");
const APP_URI = "ui://explainer-video/studio.html";

function loadStylesCatalog() {
  const stylesDir = path.join(REPO_ROOT, "styles");
  if (!fs.existsSync(stylesDir)) return [];
  const entries = fs.readdirSync(stylesDir, { withFileTypes: true });
  const styles = [];
  for (const ent of entries) {
    if (!ent.isDirectory()) continue;
    const jsonPath = path.join(stylesDir, ent.name, "style.json");
    if (!fs.existsSync(jsonPath)) continue;
    try {
      const data = JSON.parse(fs.readFileSync(jsonPath, "utf-8"));
      styles.push(data);
    } catch {
      // ignore malformed draft
    }
  }
  styles.sort((a, b) => (a.order || 999) - (b.order || 999));
  return styles;
}

function loadAppHtml() {
  const htmlPath = process.env.EXPLAINER_STUDIO_HTML || path.join(__dirname, "studio-app.html");
  return fs.readFileSync(htmlPath, "utf-8");
}

const TOOLS = [
  {
    name: "open_explainer_studio",
    title: "Open Explainer Studio",
    description:
      "Browse 100+ YouTube 3D & animation styles and developer 3D launches in Explainer Video Studio. Search 132 deterministic templates, preview palettes, choose 16:9 or 9:16 and start a video prompt.",
    inputSchema: {
      type: "object",
      properties: {
        station: {
          type: "string",
          description: "Optional category ID (01-product-launch, 02-viral-shorts, 03-ai-tech, 04-documentary, 05-finance-maps, 06-science-3d, 07-courses-books, 08-creative-brand)",
        },
        query: {
          type: "string",
          description: "Optional YouTube channel, @handle or keyword (Vox, @kurzgesagt, map, finance, 3D)",
        },
        aspect: {
          type: "string",
          enum: ["16:9", "9:16"],
          description: "Preferred default aspect ratio",
        },
      },
    },
    _meta: {
      ui: {
        resourceUri: APP_URI,
        visibility: ["model", "app"],
      },
      "com.google.antigravity/ui": {
        entrypoints: [
          { type: "aux_pane", title: "Explainer Studio" },
          { type: "global", title: "Explainer Studio" },
        ],
      },
    },
  },
  {
    name: "list_explainer_styles",
    title: "List Explainer Video Styles",
    description: "Find 100+ YouTube 3D & animation styles and developer launch templates by channel name, @handle, keyword or category.",
    inputSchema: {
      type: "object",
      properties: {
        station: { type: "string", description: "Optional station prefix filter" },
        query: { type: "string", description: "Optional search keyword" },
      },
    },
    _meta: {
      ui: { visibility: ["model", "app"] },
    },
  },
  {
    name: "get_style_spec",
    title: "Get Explainer Style Specification",
    description: "Read the complete STYLE.md director specification, palette, sound cues, and demo reference path for a given style slug.",
    inputSchema: {
      type: "object",
      properties: {
        styleId: { type: "string", description: "Style folder slug, e.g., 'vox-halftone' or 'kurzgesagt-cosmos'" },
      },
      required: ["styleId"],
    },
    _meta: {
      ui: { visibility: ["model", "app"] },
    },
  },
];

function filterStyles(styles, { station, query } = {}) {
  let res = styles;
  if (station && station !== "all") {
    res = res.filter((s) => String(s.station).toLowerCase().includes(String(station).toLowerCase()));
  }
  if (query && query.trim()) {
    const q = query.trim().toLowerCase();
    res = res.filter((s) =>
      [
        s.id,
        s.benchmarkChannel?.name,
        s.benchmarkChannel?.handle,
        s.titleEn,
        s.titleZh,
        s.taglineEn,
        s.taglineZh,
        s.stationTitleEn,
        ...(s.bestForEn || []),
        ...(s.tech || []),
      ]
        .filter(Boolean)
        .join(" ")
        .toLowerCase()
        .includes(q)
    );
  }
  return res;
}

function handleRequest(msg) {
  const { id, method, params = {} } = msg;

  if (method === "initialize") {
    return {
      jsonrpc: "2.0",
      id,
      result: {
        protocolVersion: "2024-11-05",
        capabilities: {
          tools: {},
          resources: {},
        },
        serverInfo: {
          name: "explainer-video-studio",
          version: "1.0.0",
        },
      },
    };
  }

  if (method === "ping") {
    return { jsonrpc: "2.0", id, result: {} };
  }

  if (method === "resources/list") {
    return {
      jsonrpc: "2.0",
      id,
      result: {
        resources: [
          {
            uri: APP_URI,
            name: "Explainer Video Studio",
            description: "Explore 100+ YouTube 3D & animation styles and developer launches in pure code at $0 API cost.",
            mimeType: "text/html;profile=mcp-app",
            _meta: { ui: { prefersBorder: false } },
          },
        ],
      },
    };
  }

  if (method === "resources/read") {
    if (params.uri !== APP_URI) {
      return {
        jsonrpc: "2.0",
        id,
        error: { code: -32602, message: `Unknown resource URI: ${params.uri}` },
      };
    }
    return {
      jsonrpc: "2.0",
      id,
      result: {
        contents: [
          {
            uri: APP_URI,
            mimeType: "text/html;profile=mcp-app",
            text: loadAppHtml(),
            _meta: { ui: { prefersBorder: false } },
          },
        ],
      },
    };
  }

  if (method === "tools/list") {
    return { jsonrpc: "2.0", id, result: { tools: TOOLS } };
  }

  if (method === "tools/call") {
    const toolName = params.name;
    const args = params.arguments || {};
    const allStyles = loadStylesCatalog();

    if (toolName === "open_explainer_studio" || toolName === "list_explainer_styles") {
      const matched = filterStyles(allStyles, args);
      const stationsMap = new Map();
      for (const s of allStyles) {
        if (!stationsMap.has(s.station)) {
          stationsMap.set(s.station, { id: s.station, titleEn: s.stationTitleEn, titleZh: s.stationTitleZh });
        }
      }
      const summaryLines = matched.map(
        (s) => `- \`${s.id}\` (${s.titleEn} / ${s.titleZh}) [${s.station}]: ${s.taglineEn}`
      );
      return {
        jsonrpc: "2.0",
        id,
        result: {
          content: [
            {
              type: "text",
              text:
                `Loaded ${matched.length} of ${allStyles.length} pure-code explainer styles.\n` +
                summaryLines.slice(0, 32).join("\n"),
            },
          ],
          structuredContent: {
            repoRoot: REPO_ROOT,
            selectedAspect: args.aspect || "16:9",
            initialStation: args.station || "all",
            initialQuery: args.query || "",
            stations: Array.from(stationsMap.values()),
            styles: matched,
            allStyles,
          },
        },
      };
    }

    if (toolName === "get_style_spec") {
      const slug = String(args.styleId || "").trim();
      const styleDir = path.join(REPO_ROOT, "styles", slug);
      const mdPath = path.join(styleDir, "STYLE.md");
      const jsonPath = path.join(styleDir, "style.json");
      if (!fs.existsSync(mdPath) || !fs.existsSync(jsonPath)) {
        return {
          jsonrpc: "2.0",
          id,
          result: {
            isError: true,
            content: [{ type: "text", text: `Style '${slug}' not found in ${path.join(REPO_ROOT, "styles")}` }],
          },
        };
      }
      const meta = JSON.parse(fs.readFileSync(jsonPath, "utf-8"));
      const styleMd = fs.readFileSync(mdPath, "utf-8");
      return {
        jsonrpc: "2.0",
        id,
        result: {
          content: [
            {
              type: "text",
              text: `# ${meta.titleEn} (${meta.id})\nDemo file: ${path.join(styleDir, "demo/index.html")}\n\n${styleMd}`,
            },
          ],
          structuredContent: { meta, styleMd, demoPath: path.join(styleDir, "demo/index.html") },
        },
      };
    }

    return {
      jsonrpc: "2.0",
      id,
      error: { code: -32601, message: `Unknown tool: ${toolName}` },
    };
  }

  // Notifications have no id and expect no response
  if (id === undefined || id === null) return null;

  return {
    jsonrpc: "2.0",
    id,
    error: { code: -32601, message: `Method not found: ${method}` },
  };
}

const rl = readline.createInterface({ input: process.stdin, terminal: false });
rl.on("line", (line) => {
  const trimmed = line.trim();
  if (!trimmed) return;
  try {
    const msg = JSON.parse(trimmed);
    const resp = handleRequest(msg);
    if (resp) {
      process.stdout.write(JSON.stringify(resp) + "\n");
    }
  } catch (err) {
    process.stdout.write(
      JSON.stringify({
        jsonrpc: "2.0",
        id: null,
        error: { code: -32700, message: `Parse error: ${err.message}` },
      }) + "\n"
    );
  }
});
