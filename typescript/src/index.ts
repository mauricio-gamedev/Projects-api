import { Agent, run } from "@openai/agents";

import { ensureApiKeyConfigured } from "./config.js";

async function main(): Promise<void> {
  const prompt = process.argv.slice(2).join(" ").trim();
  if (!prompt) {
    throw new Error('Usage: npm run dev -- "Your prompt here"');
  }

  ensureApiKeyConfigured();

  const agent = new Agent({
    name: "Projects API Assistant",
    instructions:
      "You are the Projects API assistant. Answer the user's request clearly, accurately, and concisely. Do not claim to have performed actions you did not perform.",
  });

  const result = await run(agent, prompt);
  console.log(result.finalOutput ?? "");
}

main().catch((error: unknown) => {
  const message = error instanceof Error ? error.message : "An unexpected error occurred.";
  console.error(message);
  process.exitCode = 1;
});
