# Batch File Renamer

A small desktop app for batch-renaming files. It shows a preview before changing anything and lets you apply multiple methods in order:

- **Numbering** — create numbered filenames and keep each file's extension.
- **Add text** — add text to the beginning of each filename.
- **Replace text** — find and replace part of each filename.

## Getting started

### 1. Install Python

1. Open [python.org/downloads](https://www.python.org/downloads/) in your browser.
2. Download Python 3.10 or later for Windows.
3. Run the downloaded installer.
4. On the first installer screen, check **Add Python to PATH**.
5. Click **Install Now** and wait for setup to finish.

The app uses Python's built-in Tkinter interface and does not need extra packages.

### 2. Get the program files

If you downloaded this project from GitHub:

1. Open the repository page.
2. Click the green **Code** button, then click **Download ZIP**.
3. When the download finishes, open the ZIP file.
4. Click **Extract all** and choose where to save the folder.

The extracted folder should contain `number_files.py`, `README.md`, and `LICENSE`.

### 3. Start the app

1. Open the extracted `number-files` folder in File Explorer.
2. Click the address bar, type `powershell`, and press **Enter**. A PowerShell window opens in that folder.
3. Type this command and press **Enter**:

   ```powershell
   py number_files.py
   ```

4. The **Batch File Renamer** window should open. Keep the PowerShell window open while using the app.

If Windows says that `py` is not recognized, try `python number_files.py`. If neither command works, restart the computer after installing Python and try again.

## Rename files

### 1. Add files to the batch

1. Click **Add folder…**.
2. Choose the folder that contains the files you want to rename.
3. Click **Select Folder**. The app adds the files directly inside that folder to the list.
4. Check the **Original filename** column. To remove an item from the batch, select it and click **Remove selected**. Click **Clear list** to start over.

The app sorts files alphabetically. It adds files from the chosen folder only; it does not add files from subfolders. Folders themselves are not renamed.

### 2. Add a renaming method

Choose a method from the **Add a method** menu, fill in its settings, and click **Add method to list**. The method appears in the list on the right, and the preview updates.

#### Numbering

Use this to give the files a shared name and a sequence of numbers.

1. Choose **Numbering**.
2. Enter a **Filename prefix**, such as `Photo_`.
3. Enter a **Starting number**, such as `1`.
4. Enter **Number of digits**, such as `3`.
5. Click **Add method to list**.

For files sorted as `a.jpg`, `b.png`, and `c.jpg`, these settings preview `Photo_001.jpg`, `Photo_002.png`, and `Photo_003.jpg`.

#### Add text

Use this to add text to the beginning of each filename, while keeping the rest of the name and its extension.

1. Choose **Add text**.
2. Enter the text in **Text to add before filename**, such as `Vacation_`.
3. Click **Add method to list**.

For example, `beach.jpg` becomes `Vacation_beach.jpg`.

#### Replace text

Use this to find text in each filename and replace it.

1. Choose **Replace text**.
2. Enter the existing text in **Find in filename**.
3. Enter the new text in **Replace with**. Leave it empty to remove the found text.
4. Click **Add method to list**.

For example, finding `draft` and replacing it with `final` changes `draft_notes.txt` to `final_notes.txt`.

### 3. Combine methods

You can add more than one method. Methods run from top to bottom in the method list. For example:

1. Add **Numbering** with prefix `Photo_`, starting number `1`, and `3` digits.
2. Add **Add text** with the text `Trip_`.
3. The preview will show names such as `Trip_Photo_001.jpg`.

To remove a method, select it in the method list and click **Remove selected method**. The preview changes immediately.

### 4. Review and apply

1. Review the **New filename (preview)** column for every file.
2. If the names are not what you want, remove or change methods before continuing.
3. Click **Start renaming…**.
4. Read the confirmation message. Click **Yes** only if the preview is correct.
5. When the app says **Done**, the files have their new names.

The app checks for duplicate names and for names that are already used by files outside the batch. If a conflict is found, it stops without renaming files. After a successful batch, the file and method lists are cleared.

## Publish this project on GitHub

These steps use the GitHub website; Git and command-line knowledge are not required.

1. Sign in at [github.com](https://github.com/).
2. Open [github.com/new](https://github.com/new).
3. Enter `number-files` as the **Repository name**.
4. Add a short description, such as `A simple batch file renamer with a live preview`.
5. Choose **Public** to make the source code open to everyone.
6. Leave **Add a README file**, **Add .gitignore**, and **Choose a license** unchecked. This project already includes a README and MIT license.
7. Click **Create repository**.
8. On the new repository page, click **Add file**, then **Upload files**.
9. Open the extracted project folder in File Explorer. Drag `number_files.py`, `README.md`, and `LICENSE` into the GitHub upload area.
10. Scroll down and click **Commit changes**.

The repository is now public. Share its GitHub page link so other people can view or download the project.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).

