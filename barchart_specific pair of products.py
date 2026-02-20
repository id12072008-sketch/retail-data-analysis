import pandas
import ast
import matplotlib.pyplot as plt

def creating_table():

    try:

        filename='Dataset_for_table.csv'

        df=pandas.read_csv(filename)

        def parse(s):
            try:
                start=s.find("{")

                end=s.find("}")

                if start==-1 and end==-1:
                    parsed=ast.literal_eval(s)
                
                else:
                    iter=s[start:end+1]

                    parsed=ast.literal_eval(iter)

                if isinstance(parsed,(frozenset,tuple,list,set)):
                    return set(parsed)
                else:
                    return {str(parsed)}
            
            except Exception:
                return set()
            
        df['new_antecedents']=df['antecedents'].apply(parse)

        df['new_consequents']=df['consequents'].apply(parse)

        def labeling(s):
            if not s:
                return ''
            if len(s)==1:
                return next(iter(s))
            
            return ' + '.join(list(s))
        
        df['first bought products']=df['new_antecedents'].apply(labeling)

        df['products bought afterwards']=df['new_consequents'].apply(labeling)

        required=['first bought products','products bought afterwards','confidence','support','lift']

        dataset=df[required].head(1)

        #print(dataset)

        p_value = {"P-Values": 0.00013697397766705536}

        # create a one-row DataFrame from the p-value dict
        p_value_dataset = pandas.DataFrame([p_value])

        # align indices and concatenate as new columns
        dataset = dataset.reset_index(drop=True)
        p_value_dataset = p_value_dataset.reset_index(drop=True)
        dataset_updated = pandas.concat([dataset, p_value_dataset], axis=1)

        #print(dataset_updated)

        x = ['confidence = 0.01037', 'support', 'lift', 'P-Value = 0.000136']

        # extract scalar values (handle missing or empty dataset)
        try:
            y = [
                float(dataset_updated['confidence'].iloc[0]),
                float(dataset_updated['support'].iloc[0]),
                float(dataset_updated['lift'].iloc[0]),
                float(dataset_updated['P-Values'].iloc[0])
            ]
        except Exception:
            y = [0.0, 0.0, 0.0, 0.0]

        plt.title('Stats of citrus fruit + root vegetables products that 99% will be bought together',fontsize=20,fontweight='bold')
        plt.bar(x, y)
        plt.xticks(fontsize=18,fontweight='bold')
        plt.xlabel("Statistic parameters",fontsize=18,fontweight='bold')
        plt.ylabel('Statistic values',fontsize=18,fontweight='bold')
        plt.show()

    except Exception as e:
        print(f'Error: {e}')

if __name__=='__main__':
    creating_table()