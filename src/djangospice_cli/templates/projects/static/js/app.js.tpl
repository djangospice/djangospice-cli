import "@/css/theme.css";
import "@/css/app.css";


import {LibrariesInitializer,AlpineInitializer,HtmxInitializer} from "./core.js";

const app = globalThis.djangospice;

app.initializers.register("libraries", LibrariesInitializer);
app.initializers.register("htmx", HtmxInitializer);
app.initializers.register("alpine", AlpineInitializer);

app.start().catch((error) => {
    console.error(
        "Project application failed to start:",
        error
    );
});

export default app;