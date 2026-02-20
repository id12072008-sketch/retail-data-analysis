import matplotlib.pyplot as plt
import pandas
import csv

def creating_table(): 

    try:

        filename='groceries_survey_dataset.csv'

        data_list=[]

        transaction_id=0 

        with open(filename,encoding='utf-8',newline='',mode='r') as csvfile:
            reader=csv.reader(csvfile,delimiter=',')
            


            for row in reader:

                cleaned_data=','.join(row[1:]).replace("'","").replace("[","").replace("]","")

                data_list.append({
                    "Transaction_ID":transaction_id,
                    "First_Bought_Item":row[0],
                    "Bought_Items_Afterwards":cleaned_data
                })
                
                transaction_id+=1
        
        df=pandas.DataFrame(data_list)
        
        #print(dataset)

        fig,ax=plt.subplots(figsize=(10,10))

        ax.axis('off')

        table=ax.table(cellText=df.values,
                       colLabels=df.columns,
                       loc='center',
                       cellLoc='center'
                       )
        
        table.auto_set_column_width(col=list(range(len(df.columns))))

        table.set_fontsize(10)

        plt.title('Products that are usualy bought by locals')

        plt.show()

    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    creating_table()