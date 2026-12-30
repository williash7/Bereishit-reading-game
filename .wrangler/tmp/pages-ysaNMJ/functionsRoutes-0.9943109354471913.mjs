import { onRequestPost as __api_family_js_onRequestPost } from "/home/claude/bereishit-reading-game/functions/api/family.js"
import { onRequestPost as __api_stat_js_onRequestPost } from "/home/claude/bereishit-reading-game/functions/api/stat.js"

export const routes = [
    {
      routePath: "/api/family",
      mountPath: "/api",
      method: "POST",
      middlewares: [],
      modules: [__api_family_js_onRequestPost],
    },
  {
      routePath: "/api/stat",
      mountPath: "/api",
      method: "POST",
      middlewares: [],
      modules: [__api_stat_js_onRequestPost],
    },
  ]