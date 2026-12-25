// vp migrate: merged .oxlintrc.json (70071b33518c2408813894b9bc30b90f).
import { defineConfig } from "vite-plus";

export default defineConfig({
    root: "src",
    base: "./",
    build: {
        outDir: "../dist",
        emptyOutDir: true,
    },
    staged: {
        "*": "vp check --fix",
    },
    fmt: {
        ignorePatterns: [],
    },
    lint: {
        plugins: ["typescript", "unicorn", "oxc"],
        categories: {
            correctness: "error",
        },
        rules: {
            "vite-plus/prefer-vite-plus-imports": "error",
            "vite-plus/vitest-matcher-types": "error",
        },
        env: {
            builtin: true,
        },
        options: {
            typeAware: true,
            typeCheck: true,
        },
        jsPlugins: [
            {
                name: "vite-plus",
                specifier: "vite-plus/oxlint-plugin",
            },
        ],
    },
});
