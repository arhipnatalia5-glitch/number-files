"""A small batch file renamer with a live preview."""

from __future__ import annotations

import os
import uuid
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


def build_plan(files: list[Path], methods: list[dict[str, str]]) -> list[tuple[Path, str]]:
    """Return source paths and calculated destination names, without changing files."""
    ordered = sorted(files, key=lambda p: (p.name.casefold(), p.name))
    result: list[tuple[Path, str]] = []
    for index, source in enumerate(ordered):
        stem, suffix = source.stem, source.suffix
        for method in methods:
            kind = method["type"]
            if kind == "Numbering":
                stem = f'{method["prefix"]}{int(method["start"]) + index:0{int(method["width"])}d}'
            elif kind == "Add text":
                stem = f'{method["text"]}{stem}'
            elif kind == "Replace text":
                stem = stem.replace(method["find"], method["replace"])
        result.append((source, f"{stem}{suffix}"))
    return result


class NumberFilesApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Batch File Renamer")
        self.root.geometry("940x600")
        self.root.minsize(760, 480)
        self.folder = tk.StringVar()
        self.method_type = tk.StringVar(value="Numbering")
        self.prefix = tk.StringVar(value="File_")
        self.start = tk.StringVar(value="1")
        self.width = tk.StringVar(value="3")
        self.text = tk.StringVar()
        self.find_text = tk.StringVar()
        self.replace_text = tk.StringVar()
        self.status = tk.StringVar(value="Choose a folder to add files to the list.")
        self.methods: list[dict[str, str]] = []
        self._build_ui()

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=10)
        outer.pack(fill="both", expand=True)

        bar = ttk.Frame(outer)
        bar.pack(fill="x", pady=(0, 8))
        ttk.Button(bar, text="Add folder…", command=self.choose_folder).pack(side="left")
        ttk.Button(bar, text="Remove selected", command=self.remove_selected).pack(side="left", padx=6)
        ttk.Button(bar, text="Clear list", command=self.clear_files).pack(side="left")
        ttk.Label(bar, textvariable=self.folder).pack(side="right")

        body = ttk.Panedwindow(outer, orient="horizontal")
        body.pack(fill="both", expand=True)
        left = ttk.Frame(body, padding=(0, 0, 10, 0))
        right = ttk.Frame(body)
        body.add(left, weight=4)
        body.add(right, weight=3)

        ttk.Label(left, text="Files and preview", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.table = ttk.Treeview(left, columns=("old", "new"), show="headings", selectmode="extended")
        self.table.heading("old", text="Original filename")
        self.table.heading("new", text="New filename (preview)")
        self.table.column("old", width=210, anchor="w")
        self.table.column("new", width=230, anchor="w")
        scroll = ttk.Scrollbar(left, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        ttk.Label(right, text="Renaming methods", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.method_list = tk.Listbox(right, height=8, activestyle="dotbox")
        self.method_list.pack(fill="x")
        ttk.Label(right, text="Methods run from top to bottom.").pack(anchor="w", pady=(3, 10))

        ttk.Label(right, text="Add a method:").pack(anchor="w")
        selector = ttk.Combobox(right, textvariable=self.method_type, values=("Numbering", "Add text", "Replace text"), state="readonly")
        selector.pack(fill="x", pady=(3, 8))
        selector.bind("<<ComboboxSelected>>", lambda _event: self._show_method_fields())
        self.fields = ttk.Frame(right)
        self.fields.pack(fill="x")
        self._show_method_fields()
        ttk.Button(right, text="Add method to list", command=self.add_method).pack(fill="x", pady=(8, 4))
        ttk.Button(right, text="Remove selected method", command=self.remove_method).pack(fill="x")

        ttk.Separator(outer).pack(fill="x", pady=8)
        bottom = ttk.Frame(outer)
        bottom.pack(fill="x")
        ttk.Label(bottom, textvariable=self.status).pack(side="left", fill="x", expand=True)
        ttk.Button(bottom, text="Start renaming…", command=self.rename_files).pack(side="right")

    def _show_method_fields(self) -> None:
        for child in self.fields.winfo_children():
            child.destroy()
        kind = self.method_type.get()
        if kind == "Numbering":
            self._field("Filename prefix", self.prefix, 0)
            self._field("Starting number", self.start, 1)
            self._field("Number of digits", self.width, 2)
        elif kind == "Add text":
            self._field("Text to add before filename", self.text, 0)
        else:
            self._field("Find in filename", self.find_text, 0)
            self._field("Replace with", self.replace_text, 1)

    def _field(self, label: str, variable: tk.StringVar, row: int) -> None:
        ttk.Label(self.fields, text=label).grid(row=row, column=0, sticky="w", pady=2)
        ttk.Entry(self.fields, textvariable=variable).grid(row=row, column=1, sticky="ew", padx=(8, 0), pady=2)
        self.fields.columnconfigure(1, weight=1)

    def choose_folder(self) -> None:
        selected = filedialog.askdirectory(title="Choose a folder with files")
        if not selected:
            return
        self.folder.set(selected)
        files = sorted((p for p in Path(selected).iterdir() if p.is_file()), key=lambda p: (p.name.casefold(), p.name))
        existing = {str(self.table.item(row, "values")[0]).casefold() for row in self.table.get_children()}
        for path in files:
            if path.name.casefold() not in existing:
                self.table.insert("", "end", values=(str(path), ""))
        self.refresh()

    def _files(self) -> list[Path]:
        return [Path(self.table.item(row, "values")[0]) for row in self.table.get_children()]

    def _plan(self) -> list[tuple[Path, str]]:
        return build_plan(self._files(), self.methods)

    def refresh(self) -> None:
        try:
            plan = self._plan()
        except (ValueError, KeyError) as exc:
            self.status.set(f"Check the settings: {exc}")
            return
        for row, (_source, new_name) in zip(self.table.get_children(), plan):
            old_path = self.table.item(row, "values")[0]
            self.table.item(row, values=(old_path, new_name))
        self.status.set(f"Files in list: {len(plan)}. Folders are not renamed.")

    def add_method(self) -> None:
        kind = self.method_type.get()
        method: dict[str, str] = {"type": kind}
        if kind == "Numbering":
            try:
                start, width = int(self.start.get()), int(self.width.get())
            except ValueError:
                messagebox.showerror("Check settings", "The starting number and digit count must be whole numbers.", parent=self.root)
                return
            prefix = self.prefix.get()
            if start < 0 or width < 1 or width > 12 or any(c in prefix for c in '<>:"/\\|?*') or prefix.endswith((" ", ".")):
                messagebox.showerror("Check settings", "Use a starting number of 0 or greater, 1–12 digits, and a valid filename prefix.", parent=self.root)
                return
            method.update(prefix=prefix, start=str(start), width=str(width))
            label = f"Numbering: {prefix}[number], start {start}, {width} digits"
        elif kind == "Add text":
            method.update(text=self.text.get())
            label = f"Add text: {self.text.get()}"
        else:
            if not self.find_text.get():
                messagebox.showerror("Check settings", "Enter the text to find.", parent=self.root)
                return
            method.update(find=self.find_text.get(), replace=self.replace_text.get())
            label = f"Replace: {self.find_text.get()} → {self.replace_text.get()}"
        self.methods.append(method)
        self.method_list.insert("end", label)
        self.refresh()

    def remove_method(self) -> None:
        selection = self.method_list.curselection()
        if selection:
            index = selection[0]
            self.method_list.delete(index)
            self.methods.pop(index)
            self.refresh()

    def remove_selected(self) -> None:
        for row in self.table.selection():
            self.table.delete(row)
        self.refresh()

    def clear_files(self) -> None:
        for row in self.table.get_children():
            self.table.delete(row)
        self.refresh()

    def rename_files(self) -> None:
        plan = self._plan()
        if not plan:
            messagebox.showinfo("No files", "Add files from a folder first.", parent=self.root)
            return
        names = [name.casefold() for _, name in plan]
        if len(names) != len(set(names)):
            messagebox.showerror("Duplicate filenames", "The methods create duplicate filenames. Change the settings.", parent=self.root)
            return
        sources = {source.resolve() for source, _ in plan}
        for source, name in plan:
            target = source.with_name(name)
            if target.exists() and target.resolve() not in sources:
                messagebox.showerror("Filename already exists", f"A file already exists with this name:\n{name}\n\nNo files were renamed.", parent=self.root)
                return
        if not messagebox.askyesno("Confirm batch", f"Rename {len(plan)} files?\n\nReview the preview before continuing.", parent=self.root):
            return

        staged: list[tuple[Path, Path]] = []
        completed: list[tuple[Path, Path]] = []
        try:
            for source, _ in plan:
                temp = source.with_name(f".batch-renamer-{uuid.uuid4().hex}.tmp")
                os.rename(source, temp)
                staged.append((source, temp))
            for (source, name), (_, temp) in zip(plan, staged):
                target = source.with_name(name)
                os.rename(temp, target)
                completed.append((target, source))
        except OSError as exc:
            for current, original in reversed(completed):
                try:
                    os.rename(current, original)
                except OSError:
                    pass
            for original, temp in staged:
                if temp.exists():
                    try:
                        os.rename(temp, original)
                    except OSError:
                        pass
            messagebox.showerror("Could not finish", f"Error: {exc}\nThe app tried to restore the original filenames.", parent=self.root)
            return
        messagebox.showinfo("Done", f"Renamed {len(plan)} files.", parent=self.root)
        self.clear_files()
        self.methods.clear()
        self.method_list.delete(0, "end")


def main() -> None:
    root = tk.Tk()
    NumberFilesApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

