// OpenCode 2 plugin. It only registers the bundled skill; all other files are read by the agent.
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const ID = "github-markdown";
const file = new URL(`./skills/${ID}/SKILL.md`, import.meta.url);

export default {
  id: "github-markdown-skill",
  async setup(ctx) {
    const text = await readFile(file, "utf8");
    const [, frontmatter, content] = text.match(/^---\r?\n(.*?)\r?\n---\r?\n(.*)$/s);
    const [, description] = frontmatter.match(/^description: (".*")\r?$/m);
    await ctx.skill.transform((editor) => {
      if (editor.get(ID)) return; // the user's own copy wins
      editor.add({
        id: ID,
        name: ID,
        description: JSON.parse(description),
        path: fileURLToPath(file),
        content,
      });
    });
  },
};
