import "@/css/app.css";

import {Libraries } from "./libs.js";

const app = globalThis.djangospice;

app.initializers.register("libraries", Libraries);

app.start().catch((error) => {
    console.error(
        "Project application failed to start:",
        error
    );
});

export default app;