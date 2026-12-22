import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { title: "Universal AI Problem Solver", description: "A modular AI problem-solving workspace" };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
