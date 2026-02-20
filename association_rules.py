import pandas
from mlxtend.frequent_patterns import apriori,association_rules

def creating_association_rules():

    try:

        filepath='formated_groceries.csv'

        df=pandas.read_csv(filepath)

        dummies=pandas.crosstab(
            index=df['Transaction_ID'],
            columns=df['Product']
        ).astype(bool)
        
        frequent_itemsets=apriori(
            dummies,
            min_support=0.01,
            use_colnames=True
        )

        rules=association_rules(
            frequent_itemsets,
            metric='lift',
            min_threshold=1.0
        )

        rules=rules.sort_values('confidence',ascending=False)

        #print(rules.head(10))

        required=['antecedents','consequents','confidence','lift','support']

        dataset=rules[required]

        dataset.to_csv('Dataset_for_table.csv',index=False)

    except Exception as e:
        print(f'Error: {e}')

if __name__=='__main__':
    creating_association_rules()