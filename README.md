# Marcos Inzaurralde — website and ComfyUI notebook

This repository contains a small static [Astro](https://astro.build/) site and an independent Google Colab notebook for ComfyUI. The notebook is not needed to build the site.

## Website development

Requirements: Node.js 22.23.4 or newer, npm 9.6.5 or newer, and Python 3 for the offline notebook tests. The exact Node packages are recorded in `package-lock.json`.

```sh
npm ci
npm run dev          # local development server
npm run check        # Astro and TypeScript diagnostics
npm test             # offline notebook tests
npm run build        # static files in dist/
npm run preview      # preview the built site
```

The site uses plain CSS; there is no Tailwind dependency. Change the homepage in `src/pages/index.astro`. Astro's canonical site URL is configured in `astro.config.mjs`; change it if deploying to another domain.

### Deployment

Configure GitHub Pages or another static hosting provider to publish the output of `npm run build` from `dist/`. For GitHub Pages, use a GitHub Actions deployment workflow or a provider that supports publishing the build artifact. The included CI validates the build but **does not deploy it**. The configured URL assumes a user site at the root of `marcosinzaurralde95.github.io`; a project subpath requires Astro's `base` setting as well. No credentials or hosting configuration are included.

## ComfyUI on Google Colab

[Open the notebook in Colab](https://colab.research.google.com/github/marcosinzaurralde95/marcosinzaurralde95.github.io/blob/main/notebooks/comfyui_colab_with_manager.ipynb). Select a GPU runtime in Colab, run the cells in order, and wait for each setup step to finish. Colab availability, GPU type, runtime duration, storage and quotas depend on the account and current Colab limits; check them before use. Setup needs network access and sufficient disk space. Models are not included and none are downloaded automatically: choose and uncomment a trusted model in the optional downloads cell, checking its license, access requirements and available space. Prefer `safetensors` over pickle-based model files and verify downloaded files independently.

By default the workspace is `/content/ComfyUI` and disappears when the runtime is reset. Set `USE_GOOGLE_DRIVE` to save it under `/content/drive/MyDrive/ComfyUI`; mounting Drive grants the runtime and installed code access to Drive files. Back up existing work before changing versions or installing custom nodes. `USE_COMFYUI_MANAGER` installs the Manager; `INSTALL_CUSTOM_NODES_DEPENDENCIES` is off by default and requires the Manager. Only enable it for custom nodes you trust: installing dependencies and loading nodes can execute third-party code.

The notebook selects explicit Git revisions for ComfyUI and Manager and refuses to overwrite a different or dirty existing checkout. For an existing installation, back it up and use a separate workspace or deliberately migrate and review it; the notebook never resets it. The legacy `custom_nodes/ComfyUI-Manager` folder must be backed up and migrated to `custom_nodes/comfyui-manager` before setup; do not keep both. To update, review upstream release notes and change the two revision constants, then create a fresh workspace or update an existing one deliberately.

Python dependencies are installed from the selected upstream `requirements.txt` files. Some of those requirements are not pinned, and Colab's preinstalled packages and CUDA environment change, so **the Git pins alone do not make the Python environment fully reproducible**. Record `python -m pip freeze` after a successful run and validate a compatible constraints file before relying on an identical environment. This notebook has not been integration-tested in Colab as part of CI.

### Access and troubleshooting

The launch cell binds ComfyUI to localhost and opens it through Colab's authenticated iframe. Do not share your runtime with untrusted people. The notebook no longer creates public Cloudflare or localtunnel URLs: a public tunnel could allow anyone with its URL to interact with ComfyUI and potentially access files or run installed code. If remote sharing is necessary, independently configure authentication and access controls, understand the exposure, and stop the tunnel when finished. Colab's proxy may limit live previews.

- **Setup fails:** inspect the first error, network access and disk space. Failed commands stop setup rather than silently continuing. A partially cloned folder may need to be backed up or removed manually before retrying.
- **Checkout mismatch or local changes:** back up the directory, then use a clean workspace or intentionally update it; do not discard changes blindly.
- **No interface:** confirm setup completed and the GPU runtime is available; check the server output. The iframe waits up to 180 seconds. Stop the running cell before restarting the server.
- **Package or CUDA conflicts:** restart the runtime and review the selected upstream revisions, Colab versions and installation errors; do not ignore dependency errors.

CI runs without a GPU or network-dependent notebook execution; it checks notebook structure and setup-option behavior, type diagnostics and the site build. A real Colab run is still needed to verify upstream package compatibility, GPU execution and iframe behavior.
