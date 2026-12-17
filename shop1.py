from dataclasses import dataclass, field
from juno import ui


@dataclass
class Item:
    id: str
    name: str = None
    category: str = None
    bought: bool = False
    
    

@dataclass
class State:
    #categories: dict[int: str] = field(default_factory=dict)
    #shopping: list[Item] = field(default_factory=list)
    
    categories: list[str] = field(default_factory=lambda:["Meat","Dairy","Bread"])
    
    shopping: list[Item] = field(default_factory=lambda:[Item(id="1", name="Milk", category="Dairy", bought= False), Item(id="2",name="Bread",category="Bread",bought= False),Item(id="3", name="Salmon", category="Meat", bought= False)])
    
    new_item: str = ""
    
    @property
    def next_id(self):
        return str(len(self.shopping)+1)
        
    
    
    
    def item_bought(self,id):
        index = next((i for i, item in enumerate(self.shopping) if item.id == id), None)
        if index is not None:
            self.shopping[index].bought = not self.shopping[index].bought
    
    def set_new_item(self,name):
        self.new_item = name
        
    def add_item(self):
        if self.new_item == "" or self.new_item is None:
            return
        item = Item(id=self.next_id, name=self.new_item, category="Dairy", bought=False)
        self.shopping.append(item)
    

state = State()

def body(s):
    def table_row(item):
        return ui.HStack(
        ui.Text(item.name) if item.bought == False else ui.Text(f"~~{item.name}~~",markdown=True),
        ui.Spacer(),
        ui.Image(symbol="checkmark", color="blue") if item.bought == True else ui.Image(symbol="circle", color="red")
        )
        
    add_view = ui.HStack(
    ui.Button("Add",on_press=s.add_item, style="filled"),
    ui.TextField("Item to add", text=s.new_item, on_change=s.set_new_item)
    )
    
    view = ui.VStack(
    ui.List(sorted(s.shopping,key=lambda item: item.category), item_key=lambda item: item.id, row=table_row, section=lambda item: item.category, on_select=s.item_bought),
    add_view,
    spacing=16,padding=20,width="fill",max_width=680)
    
    return view
    
if __name__ == "__main__":
    ui.run(body,state,title="Shopping")

