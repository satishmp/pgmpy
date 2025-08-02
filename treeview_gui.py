import tkinter as tk
from tkinter import ttk

class TreeviewGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Treeview with Horizontal Scrollbars")
        self.root.geometry("800x600")
        
        # Create main frame
        main_frame = ttk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create a frame for the treeview and scrollbars
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Define columns with wider content to demonstrate horizontal scrolling
        columns = ("ID", "Name", "Department", "Email", "Phone", "Address", "City", "Country", "Salary", "Start Date")
        
        # Create Treeview widget
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings', height=15)
        
        # Configure column headings and widths
        self.tree.heading('#0', text='Employee')
        self.tree.column('#0', width=120, minwidth=50, stretch=False)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, minwidth=100, stretch=False)
        
        # Create vertical scrollbar
        v_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Create horizontal scrollbar
        h_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        # Pack layout for treeview and scrollbars
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        

        
        # Add some control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Add Item", command=self.add_item).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Remove Selected", command=self.remove_item).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Clear All", command=self.clear_tree).pack(side=tk.LEFT)
        

    
    def add_item(self):
        """Add a new item to the treeview with longer content to test horizontal scrolling"""
        import random
        new_id = f"{random.randint(100, 999)}"
        # Create longer content to demonstrate horizontal scrolling
        new_data = (
            new_id, 
            "New Employee with a Very Long Name", 
            "General Department", 
            "very.long.email.address@company-with-long-domain-name.com", 
            "+1-555-XXXX-EXTENSION-123", 
            "123 Very Long Street Address with Apartment Number 456B", 
            "New York City", 
            "United States of America", 
            "$60,000.00", 
            "2024-01-01"
        )
        
        # Add to General department or create it
        general_item = None
        for item in self.tree.get_children():
            if self.tree.item(item)['text'] == "General Department":
                general_item = item
                break
        
        if not general_item:
            general_item = self.tree.insert('', 'end', text="General Department", open=True)
        
        self.tree.insert(general_item, 'end', text="New Employee with a Very Long Name", values=new_data)
    
    def remove_item(self):
        """Remove selected item from treeview"""
        selected = self.tree.selection()
        if selected:
            for item in selected:
                self.tree.delete(item)
    
    def clear_tree(self):
        """Clear all items from treeview"""
        for item in self.tree.get_children():
            self.tree.delete(item)

def main():
    root = tk.Tk()
    app = TreeviewGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()