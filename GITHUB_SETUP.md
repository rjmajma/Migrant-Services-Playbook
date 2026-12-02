# Publish the Playbook on GitHub Pages

The website is already built. You can publish it from your empty repository without installing anything.

## 1. Unzip the Package

Open the extracted `github-pages-site` folder. Its contents include `docs`, `content`, `theme`, `media`, and this guide.

Upload the **contents of that folder**, not the ZIP itself or an extra enclosing folder. Your repository should contain `docs/index.html` directly under its top level.

## 2. Add the Files to Your Empty Repository

Open the repository in GitHub. On the empty-repository page, use **uploading an existing file**. If the repository already has a README, use **Add file → Upload files**.

Drag the extracted files and folders into the upload area, preserving their folder structure. Enter a message such as “Add playbook website” and choose **Commit changes**. A commit is a saved version of your files.

The finished structure should begin like this:

```text
your-repository/
  docs/
    index.html
    module-1.html
    ...
    assets/
  content/
  theme/
  media/
  automation/
  tools/
  preview/
  build.py
  requirements.txt
  README.md
  GITHUB_SETUP.md
  PLATAFORMA_PREVIEW.md
```

For the simplest first upload, only `docs/` is needed to display the site. Keeping the other files in the repository makes future editing easier. The complete package is small enough for ordinary browser uploads.

## 3. Turn On GitHub Pages

Open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**. Select **main**, choose **/docs**, then **Save**. If your default branch has another name, choose that branch instead. These are GitHub's supported branch-publishing settings. [Official instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

GitHub Free supports Pages from public repositories; private-repository support depends on the plan. If the setting is unavailable, check repository permissions and your account's plan. [GitHub Pages availability](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## 4. Visit and Check the Site

After the deployment finishes, use **Visit site** in Pages settings. For a normal project repository, the address has the form `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`. GitHub says publishing can take up to ten minutes. [Creating a Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site).

Open Module 1 and try the embedded filters. Check the glossary, the actual Plataforma screenshot, and the site on your phone. The demo runs in the page; there is no separate database or platform installation.

The draft label and author questions are intentionally still visible. Answer them in `content/open-questions.md` and update the relevant passages before presenting the text as a final edition.

## 5. Make Later Changes

For occasional updates, edit the files in `content/`, rebuild using the commands in the [README](README.md), and upload the changed source and `docs/` files. With branch publishing, changing only `content/` does not change the public pages; `docs/` must be rebuilt.

To change the look, edit `theme/styles.css`. To change the interactive illustration, edit `theme/demo.html`, `theme/demo.css`, and `theme/demo.js`. The source screenshot is in `media/plataforma-demo.png`.

## Optional: Publish Automatically When You Edit the Text

This removes the need to rebuild on your computer. It is useful if you want to edit the playbook directly in GitHub's browser editor.

1. Upload the complete package, including `content/`, `theme/`, `media/`, `build.py`, `requirements.txt`, and `tools/check_site.py`.
2. Change **Settings → Pages → Source** to **GitHub Actions**. [GitHub's workflow setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
3. In **Code**, select **Add file → Create new file**. Name it `.github/workflows/pages.yml`.
4. Copy the entire contents of `automation/publish.yml` into the new file. Commit it to `main`. If your default branch has another name, change `branches: [main]` in that file.
5. Check the **Actions** tab for **Publish playbook**. It builds and checks the pages, then publishes them. Later text edits on the default branch follow the same process.

This workflow publishes the rebuilt site directly; it does not commit generated HTML back into `docs/`. Under this setup, treat the editable source files as authoritative. [GitHub's Pages workflow template](https://github.com/actions/starter-workflows/blob/main/pages/static.yml).

## If Something Looks Wrong

| Symptom | Check |
|---|---|
| A 404 page | Confirm `docs/index.html` exists at the expected path and the deployment has finished. |
| Plain text or missing styling | Confirm `docs/assets/` was uploaded with its files. |
| No demo | Confirm `docs/assets/demo.html`, `demo.css`, and `demo.js` are present and JavaScript is enabled. |
| Updated wording is missing | With branch publishing, rebuild and upload `docs/`. With Actions, inspect the latest run. |
| The site shows an old version | Reload after deployment finishes; check that the correct branch and folder are selected. |
| Automatic build fails | Open the failed Actions run and read the first failing step; verify that all source folders were uploaded. |

No custom domain is required. All internal links are relative, so the same files work under your repository's name.
