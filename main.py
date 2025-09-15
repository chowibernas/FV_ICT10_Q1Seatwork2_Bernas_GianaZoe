from pyscript import display 

#HEADER
store_name = "The Italian Table" #str
owner = 'Giana Zoe Bernas' #str
year_founded = 2025 #int

#BEST SELLING FOOD TABLE
popular_item_price1 = 400 #int
popular_item_price2 = 550 #int
popular_item_price3 = 649.25 #float

#DELIVERY
has_delivery = True #bool

#PRODUCT NAMES (below are all strings)

food_name1 = 675 #int
food_name2 = 350 #int
food_name3 = 399.99 #float
food_name4 = 425 #int
food_name5 = 500 #int

#OPENING TIMES
open_close = "10am - 9pm" #str

#ALLERGENS (below are all strings)
_itlog = "Some dishes may contain egg which may cause rashes, upset stomach, or even serious reactions"
_glute = "Protein in wheat, rye, and barley. It may cause digestive issues or severe reactions"
_gatas = "Different from lactose intolerance. May cause reactions"





display(store_name, target="storeName")
display(f"Owner: {owner}", target="ownerName")
display(f"Est: {year_founded}", target="yearFounded")

#Neopolitan Pizza
display(popular_item_price1, target="popularItem_Price1")

#Pizza Bufalina
display(popular_item_price2, target="popularItem_Price2")

#Carbonara
display(popular_item_price3, target="popularItem_Price3")


display(f"Set Delivery: {has_delivery}", target="delivery_has")

#scarpiello pasta
display(food_name1, target="foodItem1")

#wedding soup
display(food_name2, target="foodItem2")

#chicken alla Cacciatora
display(food_name3, target="foodItem3")

#fagioli soup
display(food_name4, target="foodItem4")

#gnocchi
display(food_name5, target="foodItem5")


#OPENING TIMES
display(f"Open from {open_close}", target="opening_times")


#ALLERGENS
display(_glute, target="glute")
display(_itlog, target="itlog")
display(_gatas, target="gatas")

#TAX RATES

from pyscript import document, display 

def entering_taxrate(e): #e for event handling
    num1 = float(document.getElementById("input1").value)
   
    result = num1 + (num1 * 0.06)

    display(result, target="output1")
