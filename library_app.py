import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime, timedelta
import uuid



DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library_data.json")



class Colors:
    
    SIDEBAR_BG      = "#1a1a2e"
    SIDEBAR_FG      = "#a6b1c4"
    SIDEBAR_ACTIVE   = "#16213e"
    SIDEBAR_ACTIVE_FG = "#ffffff"
    SIDEBAR_HOVER    = "#0f3460"



    
    CONTENT_BG = "#f0f2f5"
    CARD_BG    = "#ffffff"



    
    PRIMARY   = "#4361ee"
    PRIMARY_H = "#3a56d4"
    SUCCESS   = "#2ec4b6"
    WARNING   = "#ff9f1c"
    DANGER    = "#e71d36"
    INFO      = "#7209b7"



    
    TEXT_DARK   = "#1a1a2e"
    TEXT_MED    = "#4a5568"
    TEXT_LIGHT  = "#a0aec0"



    
    BORDER       = "#e2e8f0"
    TABLE_ALT    = "#f7f9fc"
    TABLE_SELECT = "#e8edff"
    ENTRY_BG     = "#f7f9fc"




class LibraryApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1150x720")
        self.root.minsize(950, 600)
        self.root.configure(bg=Colors.CONTENT_BG)



        self.data = self._load_data()
        self.nav_buttons = {}
        self.current_page = None



    
        self._setup_styles()
        self._build_layout()
        self.navigate("dashboard")




    def _load_data(self):
        
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    data = json.load(f)
                data.setdefault("books", [])
                data.setdefault("issued", [])
                return data
            except (json.JSONDecodeError, IOError):
                pass
        return {"books": [], "issued": []}



    def _save_data(self):
        
        with open(DATA_FILE, "w") as f:
            json.dump(self.data, f, indent=2)



    @staticmethod
    def _new_id(prefix="B"):
        
        return f"{prefix}{uuid.uuid4().hex[:6].upper()}"



    def _find_book(self, book_id):
        
        for b in self.data["books"]:
            if b["id"] == book_id:
                return b
        return None




    def _setup_styles(self):
        s = ttk.Style()
        s.theme_use("clam")



    
        s.configure(
            "Lib.Treeview",
            background=Colors.CARD_BG,
            foreground=Colors.TEXT_DARK,
            fieldbackground=Colors.CARD_BG,
            borderwidth=0,
            rowheight=36,
            font=("Segoe UI", 10),
        )
        s.map(
            "Lib.Treeview",
            background=[("selected", Colors.TABLE_SELECT)],
            foreground=[("selected", Colors.PRIMARY)],
        )



    
        s.configure(
            "Lib.Treeview.Heading",
            background=Colors.PRIMARY,
            foreground="white",
            font=("Segoe UI Semibold", 10),
            borderwidth=0,
            relief="flat",
            padding=(10, 8),
        )
        s.map("Lib.Treeview.Heading",
              background=[("active", Colors.PRIMARY_H)])



    def _build_layout(self):
    
        self.sidebar = tk.Frame(self.root, bg=Colors.SIDEBAR_BG, width=240)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)



        self.content = tk.Frame(self.root, bg=Colors.CONTENT_BG)
        self.content.pack(side="right", fill="both", expand=True)



        self._build_sidebar()



    def _build_sidebar(self):
        sb = self.sidebar



        brand = tk.Frame(sb, bg=Colors.SIDEBAR_BG, pady=20)
        brand.pack(fill="x")
        tk.Label(brand, text="📚", font=("Segoe UI", 28),
                 bg=Colors.SIDEBAR_BG, fg="white").pack()
        tk.Label(brand, text="Library Manager",
                 font=("Segoe UI Semibold", 16),
                 bg=Colors.SIDEBAR_BG, fg="white").pack(pady=(5, 0))
        tk.Label(brand, text="Management System",
                 font=("Segoe UI", 9),
                 bg=Colors.SIDEBAR_BG, fg=Colors.TEXT_LIGHT).pack()



        tk.Frame(sb, bg=Colors.SIDEBAR_HOVER, height=1).pack(fill="x", padx=20, pady=10)



        tk.Label(sb, text="  MENU", font=("Segoe UI", 8, "bold"),
                 bg=Colors.SIDEBAR_BG, fg=Colors.TEXT_LIGHT,
                 anchor="w").pack(fill="x", padx=20, pady=(10, 5))



        items = [
            ("dashboard", "📊", "Dashboard"),
            ("books",     "📖", "Manage Books"),
            ("issue",     "📤", "Issue / Return"),
            ("overdue",   "⚠️",  "Overdue Books"),
        ]



        for pid, icon, label in items:
            frame = tk.Frame(sb, bg=Colors.SIDEBAR_BG, cursor="hand2")
            frame.pack(fill="x", padx=12, pady=2)



            lbl = tk.Label(
                frame, text=f"  {icon}  {label}",
                font=("Segoe UI", 11),
                bg=Colors.SIDEBAR_BG, fg=Colors.SIDEBAR_FG,
                anchor="w", padx=15, pady=10, cursor="hand2",
            )
            lbl.pack(fill="x")



            self.nav_buttons[pid] = (frame, lbl)



            for w in (frame, lbl):
                w.bind("<Button-1>", lambda e, p=pid: self.navigate(p))
                w.bind("<Enter>",    lambda e, p=pid: self._nav_hover(p, True))
                w.bind("<Leave>",    lambda e, p=pid: self._nav_hover(p, False))



        ft = tk.Frame(sb, bg=Colors.SIDEBAR_BG)
        ft.pack(side="bottom", fill="x", padx=20, pady=15)
        tk.Frame(ft, bg=Colors.SIDEBAR_HOVER, height=1).pack(fill="x", pady=(0, 10))
        tk.Label(ft, text="Python Tkinter Project",
                 font=("Segoe UI", 8),
                 bg=Colors.SIDEBAR_BG, fg=Colors.TEXT_LIGHT).pack()



    def _nav_hover(self, pid, entering):
        if pid == self.current_page:
            return
        frame, lbl = self.nav_buttons[pid]
        if entering:
            frame.configure(bg=Colors.SIDEBAR_HOVER)
            lbl.configure(bg=Colors.SIDEBAR_HOVER, fg=Colors.SIDEBAR_ACTIVE_FG)
        else:
            frame.configure(bg=Colors.SIDEBAR_BG)
            lbl.configure(bg=Colors.SIDEBAR_BG, fg=Colors.SIDEBAR_FG)



    def navigate(self, page_id):
        

        for pid, (frame, lbl) in self.nav_buttons.items():
            if pid == page_id:
                frame.configure(bg=Colors.SIDEBAR_ACTIVE)
                lbl.configure(bg=Colors.SIDEBAR_ACTIVE,
                              fg=Colors.SIDEBAR_ACTIVE_FG)
            else:
                frame.configure(bg=Colors.SIDEBAR_BG)
                lbl.configure(bg=Colors.SIDEBAR_BG, fg=Colors.SIDEBAR_FG)



        self.current_page = page_id



        for w in self.content.winfo_children():
            w.destroy()



        {
            "dashboard": self._page_dashboard,
            "books":     self._page_books,
            "issue":     self._page_issue_return,
            "overdue":   self._page_overdue,
        }[page_id]()




    def _header(self, parent, title, subtitle=""):
    
        hdr = tk.Frame(parent, bg=Colors.CONTENT_BG)
        hdr.pack(fill="x", padx=30, pady=(25, 15))
        tk.Label(hdr, text=title, font=("Segoe UI Semibold", 22),
                 bg=Colors.CONTENT_BG, fg=Colors.TEXT_DARK).pack(side="left")
        if subtitle:
            tk.Label(hdr, text=f"  —  {subtitle}",
                     font=("Segoe UI", 11),
                     bg=Colors.CONTENT_BG, fg=Colors.TEXT_LIGHT).pack(
                side="left", pady=(8, 0))



    def _card(self, parent, **kw):
        
        c = tk.Frame(parent, bg=Colors.CARD_BG,
                     highlightbackground=Colors.BORDER,
                     highlightthickness=1, padx=20, pady=15)
        c.pack(**kw)
        return c



    def _btn(self, parent, text, cmd, color=None, **pack_kw):
        
        color = color or Colors.PRIMARY
        b = tk.Button(
            parent, text=text, command=cmd,
            bg=color, fg="white",
            font=("Segoe UI Semibold", 10),
            relief="flat", cursor="hand2",
            padx=18, pady=8, bd=0,
            activebackground=color, activeforeground="white",
        )
        if pack_kw:
            b.pack(**pack_kw)
        return b



    def _labeled_entry(self, parent, label, row, default="", width=30):
        
        tk.Label(parent, text=label, font=("Segoe UI", 10),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_MED,
                 anchor="w").grid(row=row, column=0, sticky="w",
                                  padx=(0, 15), pady=6)
        ent = tk.Entry(parent, font=("Segoe UI", 11), width=width,
                       bg=Colors.ENTRY_BG, fg=Colors.TEXT_DARK,
                       relief="solid", bd=1,
                       insertbackground=Colors.TEXT_DARK)
        ent.grid(row=row, column=1, sticky="ew", pady=6, ipady=5)
        if default:
            ent.insert(0, default)
        return ent



    def _alt_rows(self, tree):
       
        for i, iid in enumerate(tree.get_children()):
            tree.item(iid, tags=("alt",) if i % 2 else ())
        tree.tag_configure("alt", background=Colors.TABLE_ALT)



    def _page_dashboard(self):
        self._header(self.content, "📊 Dashboard", "Overview of your library")
        
        total_titles  = len(self.data["books"])
        total_books   = sum(b.get("quantity", 0) for b in self.data["books"])
        active_issues = [i for i in self.data["issued"]
                         if not i.get("returned", False)]
        total_issued  = len(active_issues)
        total_avail   = sum(b.get("available", 0) for b in self.data["books"])
        today_str     = datetime.now().strftime("%Y-%m-%d")
        total_overdue = sum(
            1 for i in active_issues if i.get("due_date", "") < today_str
        )



        
        row = tk.Frame(self.content, bg=Colors.CONTENT_BG)
        row.pack(fill="x", padx=30, pady=10)



        stats = [
            ("📖", "Total Titles",  str(total_titles),  Colors.PRIMARY),
            ("📚", "Total Books",   str(total_books),   Colors.INFO),
            ("📤", "Issued",        str(total_issued),  Colors.WARNING),
            ("✅", "Available",     str(total_avail),   Colors.SUCCESS),
            ("⚠️",  "Overdue",       str(total_overdue), Colors.DANGER),
        ]



        for col, (icon, label, value, color) in enumerate(stats):
            row.columnconfigure(col, weight=1, uniform="st")



            card = tk.Frame(row, bg=Colors.CARD_BG,
                            highlightbackground=Colors.BORDER,
                            highlightthickness=1)
            card.grid(row=0, column=col, padx=6, pady=5, sticky="nsew")



            
            tk.Frame(card, bg=color, height=4).pack(fill="x")



            inner = tk.Frame(card, bg=Colors.CARD_BG, padx=15, pady=12)
            inner.pack(fill="both", expand=True)



            tk.Label(inner, text=icon, font=("Segoe UI", 20),
                     bg=Colors.CARD_BG).pack(anchor="w")
            tk.Label(inner, text=value, font=("Segoe UI Bold", 26),
                     bg=Colors.CARD_BG, fg=color).pack(anchor="w")
            tk.Label(inner, text=label, font=("Segoe UI", 9),
                     bg=Colors.CARD_BG, fg=Colors.TEXT_LIGHT).pack(anchor="w")



       
        act_card = self._card(self.content, fill="both",
                              expand=True, padx=30, pady=(15, 25))
        tk.Label(act_card, text="📋 Recently Issued Books",
                 font=("Segoe UI Semibold", 14),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_DARK).pack(anchor="w",
                                                               pady=(0, 10))



        recent = sorted(active_issues,
                        key=lambda x: x.get("issue_date", ""),
                        reverse=True)[:8]



        if recent:
            cols = ("Book", "Member", "Issue Date", "Due Date", "Status")
            tree = ttk.Treeview(act_card, columns=cols, show="headings",
                                height=min(len(recent), 8),
                                style="Lib.Treeview")
            for c in cols:
                tree.heading(c, text=c)
            tree.column("Book",       width=250)
            tree.column("Member",     width=180)
            tree.column("Issue Date", width=120, anchor="center")
            tree.column("Due Date",   width=120, anchor="center")
            tree.column("Status",     width=100, anchor="center")



            for rec in recent:
                bk = self._find_book(rec.get("book_id", ""))
                status = ("⚠️ Overdue" if rec.get("due_date", "") < today_str
                          else "✅ Active")
                tree.insert("", "end", values=(
                    bk["title"] if bk else "Unknown",
                    rec.get("member_name", ""),
                    rec.get("issue_date", ""),
                    rec.get("due_date", ""),
                    status,
                ))
            tree.pack(fill="both", expand=True)
            self._alt_rows(tree)
        else:
            tk.Label(
                act_card,
                text=("No books currently issued.\n"
                      "Go to  'Issue / Return'  to issue your first book!"),
                font=("Segoe UI", 12), bg=Colors.CARD_BG,
                fg=Colors.TEXT_LIGHT, justify="center",
            ).pack(expand=True, pady=40)



   
    def _page_books(self):
        self._header(self.content, "📖 Manage Books",
                     "Add, edit, search, and delete books")



       
        toolbar = tk.Frame(self.content, bg=Colors.CONTENT_BG)
        toolbar.pack(fill="x", padx=30, pady=(0, 10))



        
        sf = tk.Frame(toolbar, bg=Colors.CARD_BG,
                      highlightbackground=Colors.BORDER,
                      highlightthickness=1)
        sf.pack(side="left")
        tk.Label(sf, text="🔍", font=("Segoe UI", 12),
                 bg=Colors.CARD_BG, padx=8).pack(side="left")



        self._book_search_var = tk.StringVar()
        self._book_search_var.trace_add("write",
                                        lambda *_: self._filter_books())
        se = tk.Entry(sf, textvariable=self._book_search_var,
                      font=("Segoe UI", 11), width=30,
                      bg=Colors.CARD_BG, fg=Colors.TEXT_LIGHT,
                      relief="flat", bd=0,
                      insertbackground=Colors.TEXT_DARK)
        se.pack(side="left", ipady=8, padx=(0, 10))
        _PLACEHOLDER = "Search by title, author, or genre..."
        se.insert(0, _PLACEHOLDER)



        def _focus_in(e):
            if se.get() == _PLACEHOLDER:
                se.delete(0, "end")
                se.configure(fg=Colors.TEXT_DARK)



        def _focus_out(e):
            if not se.get():
                se.insert(0, _PLACEHOLDER)
                se.configure(fg=Colors.TEXT_LIGHT)



        se.bind("<FocusIn>",  _focus_in)
        se.bind("<FocusOut>", _focus_out)



       
        bf = tk.Frame(toolbar, bg=Colors.CONTENT_BG)
        bf.pack(side="right")
        self._btn(bf, "➕ Add Book", self._dlg_add_book,
                  Colors.SUCCESS, side="left", padx=4)
        self._btn(bf, "✏️ Edit", self._dlg_edit_book,
                  Colors.PRIMARY, side="left", padx=4)
        self._btn(bf, "🗑️ Delete", self._delete_book,
                  Colors.DANGER, side="left", padx=4)



        
        tc = self._card(self.content, fill="both", expand=True,
                        padx=30, pady=(0, 25))



        cols = ("ID", "Title", "Author", "Genre", "ISBN", "Qty", "Available")
        self._books_tree = ttk.Treeview(tc, columns=cols,
                                        show="headings",
                                        style="Lib.Treeview")
        widths = {"ID": 90, "Title": 220, "Author": 170,
                  "Genre": 120, "ISBN": 160, "Qty": 60, "Available": 80}
        for c, w in widths.items():
            self._books_tree.heading(c, text=c)
            anch = "center" if c in ("Qty", "Available", "ID") else "w"
            self._books_tree.column(c, width=w, anchor=anch)



        vsb = ttk.Scrollbar(tc, orient="vertical",
                            command=self._books_tree.yview)
        self._books_tree.configure(yscrollcommand=vsb.set)
        self._books_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")



        self._fill_books_tree()



       
        self._books_status = tk.Label(self.content, text="",
                                      font=("Segoe UI", 9),
                                      bg=Colors.CONTENT_BG,
                                      fg=Colors.TEXT_LIGHT)
        self._books_status.pack(anchor="w", padx=35, pady=(0, 5))
        self._update_books_status()



    



    def _fill_books_tree(self, books=None):
        if books is None:
            books = self.data["books"]
        self._books_tree.delete(*self._books_tree.get_children())
        for b in books:
            self._books_tree.insert("", "end", iid=b["id"], values=(
                b["id"], b["title"], b["author"],
                b.get("genre", ""), b.get("isbn", ""),
                b.get("quantity", 0), b.get("available", 0),
            ))
        self._alt_rows(self._books_tree)



    def _filter_books(self):
        q = self._book_search_var.get().lower().strip()
        placeholder = "search by title, author, or genre..."
        if not q or q == placeholder:
            self._fill_books_tree()
        else:
            self._fill_books_tree([
                b for b in self.data["books"]
                if q in b["title"].lower()
                or q in b["author"].lower()
                or q in b.get("genre", "").lower()
            ])
        self._update_books_status()



    def _update_books_status(self):
        shown = len(self._books_tree.get_children())
        total = len(self.data["books"])
        self._books_status.configure(
            text=f"Showing {shown} of {total} book(s)")



    


    def _dlg_add_book(self):
        self._book_form("Add New Book")



    def _dlg_edit_book(self):
        sel = self._books_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection",
                                   "Please select a book to edit.")
            return
        book = self._find_book(sel[0])
        if book:
            self._book_form("Edit Book", book)



    def _book_form(self, title, book=None):
        """Open modal dialog to add or edit a book."""
        dlg = tk.Toplevel(self.root)
        dlg.title(title)
        dlg.geometry("500x440")
        dlg.configure(bg=Colors.CARD_BG)
        dlg.resizable(False, False)
        dlg.transient(self.root)
        dlg.grab_set()



       
        dlg.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width()  // 2) - 250
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 220
        dlg.geometry(f"+{x}+{y}")



       
        tk.Label(dlg, text=title, font=("Segoe UI Semibold", 16),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_DARK).pack(pady=(20, 15))



        
        form = tk.Frame(dlg, bg=Colors.CARD_BG, padx=30)
        form.pack(fill="both", expand=True)
        form.columnconfigure(1, weight=1)



        fields = [
            ("Title",    "title",    ""),
            ("Author",   "author",   ""),
            ("Genre",    "genre",    ""),
            ("ISBN",     "isbn",     ""),
            ("Quantity", "quantity",  "1"),
        ]
        entries = {}
        for i, (lbl, key, default) in enumerate(fields):
            val = str(book.get(key, default)) if book else default
            entries[key] = self._labeled_entry(form, lbl, i, val)



        
        br = tk.Frame(dlg, bg=Colors.CARD_BG)
        br.pack(pady=20)



        def _save():
            t = entries["title"].get().strip()
            a = entries["author"].get().strip()
            g = entries["genre"].get().strip()
            isbn = entries["isbn"].get().strip()
            q_str = entries["quantity"].get().strip()



            if not t or not a:
                messagebox.showwarning("Missing Fields",
                                       "Title and Author are required!",
                                       parent=dlg)
                return
            try:
                qty = int(q_str)
                if qty < 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning("Invalid Quantity",
                                       "Quantity must be a positive number!",
                                       parent=dlg)
                return



            if book:                       # ── EDIT ──
                issued_count = book.get("quantity", 0) - book.get("available", 0)
                book.update({
                    "title": t, "author": a, "genre": g,
                    "isbn": isbn, "quantity": qty,
                    "available": max(0, qty - issued_count),
                })
            else:                          # ── ADD ──
                self.data["books"].append({
                    "id": self._new_id("B"),
                    "title": t, "author": a, "genre": g,
                    "isbn": isbn, "quantity": qty, "available": qty,
                })



            self._save_data()
            self._fill_books_tree()
            self._update_books_status()
            dlg.destroy()
            messagebox.showinfo(
                "Success",
                f"Book {'updated' if book else 'added'} successfully!")



        self._btn(br, "💾 Save", _save, Colors.SUCCESS, side="left", padx=8)
        self._btn(br, "Cancel", dlg.destroy, Colors.TEXT_LIGHT,
                  side="left", padx=8)







    def _delete_book(self):
        sel = self._books_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection",
                                   "Please select a book to delete.")
            return



        book_id = sel[0]
        book = self._find_book(book_id)
        if not book:
            return



    
        active = [i for i in self.data["issued"]
                  if i["book_id"] == book_id and not i.get("returned", False)]
        if active:
            messagebox.showwarning(
                "Cannot Delete",
                f"'{book['title']}' has {len(active)} active issue(s).\n"
                "Return them first!")
            return



        if messagebox.askyesno(
                "Confirm Delete",
                f"Delete '{book['title']}'?\nThis action cannot be undone."):
            self.data["books"]  = [b for b in self.data["books"]
                                   if b["id"] != book_id]
            self.data["issued"] = [i for i in self.data["issued"]
                                   if i["book_id"] != book_id]
            self._save_data()
            self._fill_books_tree()
            self._update_books_status()
            messagebox.showinfo("Deleted", "Book deleted successfully.")



   
    def _page_issue_return(self):
        self._header(self.content, "📤 Issue / Return",
                     "Manage book lending")



        top = tk.Frame(self.content, bg=Colors.CONTENT_BG)
        top.pack(fill="x", padx=30, pady=(0, 15))
        top.columnconfigure(0, weight=3)
        top.columnconfigure(1, weight=2)



        
        ic = tk.Frame(top, bg=Colors.CARD_BG,
                      highlightbackground=Colors.BORDER,
                      highlightthickness=1, padx=20, pady=15)
        ic.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        ic.columnconfigure(1, weight=1)



        tk.Label(ic, text="📤 Issue a Book",
                 font=("Segoe UI Semibold", 14),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_DARK).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))



    
        tk.Label(ic, text="Book", font=("Segoe UI", 10),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_MED).grid(
            row=1, column=0, sticky="w", pady=5)
        avail_books = [f"{b['id']} — {b['title']}"
                       for b in self.data["books"]
                       if b.get("available", 0) > 0]
        self._issue_book_var = tk.StringVar()
        ttk.Combobox(ic, textvariable=self._issue_book_var,
                     values=avail_books, state="readonly",
                     font=("Segoe UI", 10), width=32).grid(
            row=1, column=1, sticky="ew", pady=5, padx=(10, 0))



    
        tk.Label(ic, text="Member", font=("Segoe UI", 10),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_MED).grid(
            row=2, column=0, sticky="w", pady=5)
        self._issue_member = tk.Entry(ic, font=("Segoe UI", 11),
                                      bg=Colors.ENTRY_BG,
                                      relief="solid", bd=1, width=34)
        self._issue_member.grid(row=2, column=1, sticky="ew",
                                pady=5, padx=(10, 0), ipady=4)



    
        tk.Label(ic, text="Due In (days)", font=("Segoe UI", 10),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_MED).grid(
            row=3, column=0, sticky="w", pady=5)
        self._issue_days = tk.Entry(ic, font=("Segoe UI", 11),
                                    bg=Colors.ENTRY_BG,
                                    relief="solid", bd=1, width=34)
        self._issue_days.grid(row=3, column=1, sticky="ew",
                              pady=5, padx=(10, 0), ipady=4)
        self._issue_days.insert(0, "14")



        self._btn(ic, "📤 Issue Book", self._issue_book,
                  Colors.PRIMARY).grid(
            row=4, column=0, columnspan=2, pady=(15, 0), sticky="w")



        
        rc = tk.Frame(top, bg=Colors.CARD_BG,
                      highlightbackground=Colors.BORDER,
                      highlightthickness=1, padx=20, pady=15)
        rc.grid(row=0, column=1, sticky="nsew", padx=(8, 0))



        tk.Label(rc, text="📥 Return a Book",
                 font=("Segoe UI Semibold", 14),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_DARK).pack(
            anchor="w", pady=(0, 12))
        tk.Label(rc, text=("Select an issued book from the\n"
                            "table below, then click Return."),
                 font=("Segoe UI", 10),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_LIGHT,
                 justify="left").pack(anchor="w", pady=5)
        self._btn(rc, "📥 Return Selected Book",
                  self._return_book, Colors.SUCCESS).pack(
            anchor="w", pady=(15, 0))



        
        tc = self._card(self.content, fill="both", expand=True,
                        padx=30, pady=(0, 25))
        tk.Label(tc, text="📋 Currently Issued Books",
                 font=("Segoe UI Semibold", 13),
                 bg=Colors.CARD_BG, fg=Colors.TEXT_DARK).pack(
            anchor="w", pady=(0, 10))



        cols = ("Issue ID", "Book", "Member",
                "Issue Date", "Due Date", "Status")
        self._issued_tree = ttk.Treeview(
            tc, columns=cols, show="headings", style="Lib.Treeview")
        col_w = {"Issue ID": 100, "Book": 220, "Member": 160,
                 "Issue Date": 100, "Due Date": 100, "Status": 100}
        for c, w in col_w.items():
            self._issued_tree.heading(c, text=c)
            anch = "center" if c not in ("Book", "Member") else "w"
            self._issued_tree.column(c, width=w, anchor=anch)



        vsb = ttk.Scrollbar(tc, orient="vertical",
                            command=self._issued_tree.yview)
        self._issued_tree.configure(yscrollcommand=vsb.set)
        self._issued_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")



        self._fill_issued_tree()



    



    def _fill_issued_tree(self):
        self._issued_tree.delete(*self._issued_tree.get_children())
        today = datetime.now().strftime("%Y-%m-%d")
        active = sorted(
            [i for i in self.data["issued"]
             if not i.get("returned", False)],
            key=lambda x: x.get("due_date", ""))



        for idx, rec in enumerate(active):
            bk = self._find_book(rec.get("book_id", ""))
            overdue = rec.get("due_date", "") < today
            status = "⚠️ Overdue" if overdue else "✅ Active"
            tags = ("overdue",) if overdue else (("alt",) if idx % 2 else ())
            self._issued_tree.insert("", "end",
                                     iid=rec["issue_id"], values=(
                rec["issue_id"],
                bk["title"] if bk else "Unknown",
                rec.get("member_name", ""),
                rec.get("issue_date", ""),
                rec.get("due_date", ""),
                status,
            ), tags=tags)



        self._issued_tree.tag_configure("overdue", background="#fff5f5")
        self._issued_tree.tag_configure("alt", background=Colors.TABLE_ALT)



    def _issue_book(self):
        sel = self._issue_book_var.get()
        member = self._issue_member.get().strip()
        days_s = self._issue_days.get().strip()



        if not sel:
            messagebox.showwarning("Missing", "Please select a book.")
            return
        if not member:
            messagebox.showwarning("Missing",
                                   "Please enter the member's name.")
            return
        try:
            days = int(days_s)
            if days <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid",
                                   "Due days must be a positive number.")
            return



        book_id = sel.split(" — ")[0]
        book = self._find_book(book_id)
        if not book or book.get("available", 0) <= 0:
            messagebox.showwarning("Unavailable",
                                   "This book is not available.")
            return



        now = datetime.now()
        rec = {
            "issue_id":    self._new_id("I"),
            "book_id":     book_id,
            "member_name": member,
            "issue_date":  now.strftime("%Y-%m-%d"),
            "due_date":    (now + timedelta(days=days)).strftime("%Y-%m-%d"),
            "returned":    False,
        }
        self.data["issued"].append(rec)
        book["available"] = max(0, book["available"] - 1)
        self._save_data()



        messagebox.showinfo(
            "Success",
            f"'{book['title']}' issued to {member}.\n"
            f"Due: {rec['due_date']}")
        self.navigate("issue")          



    def _return_book(self):
        sel = self._issued_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection",
                                   "Select an issued book to return.")
            return



        issue_id = sel[0]
        rec = next((i for i in self.data["issued"]
                    if i["issue_id"] == issue_id), None)
        if not rec:
            return



        bk = self._find_book(rec["book_id"])
        title = bk["title"] if bk else "Unknown"



        if messagebox.askyesno(
                "Confirm Return",
                f"Return '{title}' from {rec['member_name']}?"):
            rec["returned"] = True
            rec["return_date"] = datetime.now().strftime("%Y-%m-%d")
            if bk:
                bk["available"] = min(bk["quantity"],
                                      bk["available"] + 1)
            self._save_data()
            self._fill_issued_tree()
            messagebox.showinfo("Success",
                                f"'{title}' returned successfully!")



    
    def _page_overdue(self):
        self._header(self.content, "⚠️ Overdue Books",
                     "Books past their due date")



        today_str = datetime.now().strftime("%Y-%m-%d")
        today_dt  = datetime.now()
        overdue = [i for i in self.data["issued"]
                   if not i.get("returned", False)
                   and i.get("due_date", "") < today_str]



        
        if not overdue:
            ec = self._card(self.content, fill="both", expand=True,
                            padx=30, pady=(10, 25))
            tk.Label(ec, text="🎉", font=("Segoe UI", 48),
                     bg=Colors.CARD_BG).pack(pady=(40, 10))
            tk.Label(ec, text="No Overdue Books!",
                     font=("Segoe UI Semibold", 18),
                     bg=Colors.CARD_BG, fg=Colors.SUCCESS).pack()
            tk.Label(ec,
                     text="All issued books are within their due dates.",
                     font=("Segoe UI", 12), bg=Colors.CARD_BG,
                     fg=Colors.TEXT_LIGHT).pack(pady=(5, 40))
            return



    
        warn = tk.Frame(self.content, bg="#fff5f5",
                        highlightbackground=Colors.DANGER,
                        highlightthickness=1, padx=20, pady=12)
        warn.pack(fill="x", padx=30, pady=(0, 10))
        tk.Label(warn,
                 text=f"⚠️  {len(overdue)} book(s) are overdue!",
                 font=("Segoe UI Semibold", 12),
                 bg="#fff5f5", fg=Colors.DANGER).pack(anchor="w")



    
        tc = self._card(self.content, fill="both", expand=True,
                        padx=30, pady=(5, 25))



        cols = ("Book", "Member", "Issue Date",
                "Due Date", "Days Overdue")
        tree = ttk.Treeview(tc, columns=cols, show="headings",
                            height=min(len(overdue), 15),
                            style="Lib.Treeview")
        for c in cols:
            tree.heading(c, text=c)
        tree.column("Book",         width=250)
        tree.column("Member",       width=180)
        tree.column("Issue Date",   width=120, anchor="center")
        tree.column("Due Date",     width=120, anchor="center")
        tree.column("Days Overdue", width=130, anchor="center")



        overdue.sort(key=lambda x: x.get("due_date", ""))
        for rec in overdue:
            bk = self._find_book(rec.get("book_id", ""))
            try:
                days = (today_dt -
                        datetime.strptime(rec["due_date"],
                                          "%Y-%m-%d")).days
            except (ValueError, KeyError):
                days = "?"
            tree.insert("", "end", values=(
                bk["title"] if bk else "Unknown",
                rec.get("member_name", ""),
                rec.get("issue_date", ""),
                rec.get("due_date", ""),
                f"🔴 {days} day{'s' if days != 1 else ''}",
            ))



        vsb = ttk.Scrollbar(tc, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")



    
        for i, iid in enumerate(tree.get_children()):
            tree.item(iid, tags=("alt",) if i % 2 else ())
        tree.tag_configure("alt", background="#fff0f0")





if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()