const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
export type SolveResult = { id: number; domain: string; answer: string; steps: string[]; engine: string; verified: boolean; note?: string | null };
export async function solveProblem(problem: string, domain: string): Promise<SolveResult> {
  const response = await fetch(`${API_URL}/api/solve`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ problem, domain }) });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Unable to solve this problem.");
  return data;
}
export async function getHistory() {
  const response = await fetch(`${API_URL}/api/history`, { cache: "no-store" });
  if (!response.ok) throw new Error("History service unavailable");
  return response.json();
}
