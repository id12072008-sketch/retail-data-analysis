import pandas
import csv


def formating_file():

    try:

        filepath='groceries.csv'

        transaction_id=0
        product_array=[]

        with open(filepath,mode='r',newline='',encoding='utf-8') as csvfile:
            reader=csv.reader(csvfile,delimiter=',')

            for  product_list in reader:
                for product in product_list:
                    if product.strip():
                        product_array.append({
                            "Transaction_ID":transaction_id,
                            "Product":product
                        })
                transaction_id+=1

        dataset=pandas.DataFrame(product_array)
        
        dataset.to_csv('formated_groceries.csv',index=False)


    except Exception as e:
        print(f'Error: {e}')

    except FileNotFoundError:
        print("File dosn't exist")

if __name__=="__main__":
    formating_file()