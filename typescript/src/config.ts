/** Validate that the OpenAI key is present without exposing its value. */
export function ensureApiKeyConfigured(
  apiKey: string | undefined = process.env.OPENAI_API_KEY,
): void {
  if (!apiKey?.trim()) {
    throw new Error(
      "OPENAI_API_KEY is not set. Configure it in the environment before running the agent.",
    );
  }
}
