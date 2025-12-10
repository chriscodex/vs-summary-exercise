export interface SummaryRequest {
  text: string;
}

export interface SummaryResponse {
  summary: string;
  timestamp: string;
  wordCount: number;
}

export async function createSummary(
  baseUrl: string,
  payload: SummaryRequest
): Promise<SummaryResponse> {
  const response = await fetch(`${baseUrl}/summaries`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    // error claro
    throw new Error(
      `Failed to create summary. Server responded with status ${response.status}`
    );
  }

  // parseamos JSON tipado parcialmente
  const data: { summary: string; timestamp: string } = await response.json();

  // calculamos wordCount desde el summary recibido
  const wordCount = data.summary.trim().split(/\s+/).length;

  // devolvemos el objeto completo tipado
  return {
    summary: data.summary,
    timestamp: data.timestamp,
    wordCount
  };
}
