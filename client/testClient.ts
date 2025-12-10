import { createSummary } from "./summaryClient";

async function main() {
  const result = await createSummary("http://127.0.0.1:8000", {
    text: "Hola este es un texto de prueba para verificar el cliente TypeScript"
  });

  console.log(result);
}

main();
