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
        self.tree.column('#0', width=100, minwidth=50)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, minwidth=100)
        
        # Create horizontal scrollbar
        h_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        # Create vertical scrollbar
        v_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Grid layout for treeview and scrollbars
        self.tree.grid(row=0, column=0, sticky='nsew')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        
        # Configure grid weights for proper resizing
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Add sample data to demonstrate scrolling
        self.populate_tree()
        
        # Add some control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Add Item", command=self.add_item).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Remove Selected", command=self.remove_item).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Clear All", command=self.clear_tree).pack(side=tk.LEFT)
        
    def populate_tree(self):
        """Populate the treeview with sample data"""
        # Sample data with wide content to demonstrate horizontal scrolling
        sample_data = [
            ("001", "John Smith", "Engineering", "john.smith@company.com", "+1-555-0123", "123 Main St, Apt 4B", "New York", "USA", "$85,000", "2020-01-15"),
            ("002", "Sarah Johnson", "Marketing", "sarah.johnson@company.com", "+1-555-0124", "456 Oak Avenue, Suite 200", "Los Angeles", "USA", "$72,000", "2019-03-22"),
            ("003", "Michael Brown", "Sales", "michael.brown@company.com", "+1-555-0125", "789 Pine Street, Floor 3", "Chicago", "USA", "$68,000", "2021-07-10"),
            ("004", "Emily Davis", "Human Resources", "emily.davis@company.com", "+1-555-0126", "321 Elm Road, Building A", "Houston", "USA", "$75,000", "2018-11-05"),
            ("005", "David Wilson", "Finance", "david.wilson@company.com", "+1-555-0127", "654 Birch Lane, Unit 12", "Phoenix", "USA", "$82,000", "2020-09-18"),
            ("006", "Lisa Anderson", "Engineering", "lisa.anderson@company.com", "+1-555-0128", "987 Cedar Drive, Apt 7C", "Philadelphia", "USA", "$88,000", "2019-12-03"),
            ("007", "Robert Taylor", "Operations", "robert.taylor@company.com", "+1-555-0129", "147 Maple Court, Suite 5", "San Antonio", "USA", "$71,000", "2022-02-14"),
            ("008", "Jennifer Martinez", "Marketing", "jennifer.martinez@company.com", "+1-555-0130", "258 Spruce Way, Floor 2", "San Diego", "USA", "$74,000", "2021-05-20"),
            ("009", "Christopher Lee", "Sales", "christopher.lee@company.com", "+1-555-0131", "369 Willow Street, Apt 9A", "Dallas", "USA", "$69,000", "2020-08-12"),
            ("010", "Amanda White", "Engineering", "amanda.white@company.com", "+1-555-0132", "741 Poplar Avenue, Unit 15", "San Jose", "USA", "$91,000", "2018-06-30"),
        ]
        
        for i, data in enumerate(sample_data):
            # Insert as child items under employee categories
            dept = data[2]
            
            # Check if department parent exists, if not create it
            dept_item = None
            for item in self.tree.get_children():
                if self.tree.item(item)['text'] == dept:
                    dept_item = item
                    break
            
            if not dept_item:
                dept_item = self.tree.insert('', 'end', text=dept, open=True)
            
            # Insert employee under department
            self.tree.insert(dept_item, 'end', text=data[1], values=data)
    
    def add_item(self):
        """Add a new item to the treeview"""
        import random
        new_id = f"{random.randint(100, 999)}"
        new_data = (new_id, "New Employee", "General", "new@company.com", "+1-555-XXXX", "New Address", "New City", "USA", "$60,000", "2024-01-01")
        
        # Add to General department or create it
        general_item = None
        for item in self.tree.get_children():
            if self.tree.item(item)['text'] == "General":
                general_item = item
                break
        
        if not general_item:
            general_item = self.tree.insert('', 'end', text="General", open=True)
        
        self.tree.insert(general_item, 'end', text="New Employee", values=new_data)
    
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