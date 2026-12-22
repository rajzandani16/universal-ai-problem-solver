import type { Config } from "tailwindcss";
const config: Config = { content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"], theme: { extend: { colors: { ink: "#080d1b", panel: "#111a2e", accent: "#8b5cf6" } } }, plugins: [] };
export default config;
