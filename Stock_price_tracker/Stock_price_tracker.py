def get_stock():
    stock_lst=[]
    n=int(input("Enter number of stocks : "))
    for i in range(n):
        name=input("Enter stock symbol: ")
        price=int(input("Enter stock price: "))
        stock_lst.append((name,price))
    return tuple(stock_lst)

def show_stock(stocks):
    print("\n------Stock Prices------")
    for name,price in stocks:
        print(name, ":", price)

from operator import itemgetter
def high_stock(stocks):
    high=max(stocks,key=itemgetter(1))
    print("\nHighest Stock Price:",high)

def low_stock(stocks):
    low=min(stocks,key=itemgetter(1))
    print("\nLowest Stock Price :",low)

def avg_stock(stocks):
    total=0
    for i in stocks:
        total+=i[1]
    print("Average Stock Price: ",total/len(stocks))

def main(stocks):
    while True:
        print("\n1. Show Stocks")
        print("2. Highest Price")
        print("3. Lowest Price")
        print("4. Average Price")
        print("5. Exit")
        choice=int(input("Enter choice: "))
        if choice==1:
            show_stock(stocks)
        elif choice==2:
            high_stock(stocks)
        elif choice==3:
            low_stock(stocks)
        elif choice==4:
            avg_stock(stocks)
        elif choice==5:
            print("Thank You!")
        else:
            print("Invalid Choice")
stocks=get_stock()
main(stocks)