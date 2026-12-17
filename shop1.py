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
    #shopping: list[Item] = field(default_factory=list)
    categories: list[str] = field(default_factory=lambda:["Meat","Dairy","Bread"])
    #categories: dict[int: str] = field(default_factory=dict)
    shopping: list[Item] = field(default_factory=lambda:[Item(id="1", name="Milk", category="Dairy", bought= False), Item(id="2",name="Bread",category="Bread",bought= False),Item(id="3", name="Salmon", category="Meat", bought= False)])
    
    def item_bought(self,id):
        index = next((i for i, item in enumerate(self.shopping) if item.id == id), None)
        if index is not None:
            self.shopping[index].bought = not self.shopping[index].bought
    

state = State()

def body(s):
    def table_row(item):
        return ui.HStack(
        ui.Text(item.name) if item.bought == False else ui.Text(f"~~{item.name}~~",markdown=True),
        ui.Spacer(),
        ui.Image(symbol="checkmark", color="blue") if item.bought == True else ui.Image(symbol="circle", color="red")
        )
    
    return ui.VStack(ui.Text("Shopping list goes here"),
    ui.List(sorted(s.shopping,key=lambda item: item.category), item_key=lambda item: item.id, row=table_row, section=lambda item: item.category, on_select=s.item_bought),
    spacing=16,padding=20,width="fill",max_width=680)
    
if __name__ == "__main__":
    ui.run(body,state,title="Shopping")

