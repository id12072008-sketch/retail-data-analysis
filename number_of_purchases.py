import pandas
from mlxtend.frequent_patterns import apriori, association_rules
import ast

def creating_contingency_table_values():

    try:

        filepath='Dataset_for_table.csv'

        df = pandas.read_csv(filepath)

        def parse(s):
            if not isinstance(s, str) or not s.strip():
                return set()

            try:
                parsed = ast.literal_eval(s)
            except Exception:
                # try to extract a braced sequence if present
                start = s.find('{')
                end = s.rfind('}')
                if start != -1 and end != -1 and end > start:
                    try:
                        parsed = ast.literal_eval(s[start:end+1])
                    except Exception:
                        items = [item.strip().strip('\'\"') for item in s[start+1:end].split(',') if item.strip()]
                        return set(items)
                else:
                    # fallback: treat as comma-separated or single value
                    parts = [p.strip().strip('\'\"') for p in s.split(',') if p.strip()]
                    return set(parts)

            if isinstance(parsed, (list, tuple, set, frozenset)):
                return set(parsed)
            return {str(parsed)}
            
        df['new_antecedents']=df['antecedents'].apply(parse)

        df['new_consequents']=df['consequents'].apply(parse)


        products = ['citrus fruit', 'root vegetable', 'tropical fruit', 'curd', 'yogurt']

        # Count separate purchases for each product (in different transactions)
        separate_purchases = {}

        for product in products:
            # Count transactions where this product appears in antecedents
            antecedent_count = sum(df['new_antecedents'].apply(lambda x: product in x))
            
            # Count transactions where this product appears in consequents
            consequent_count = sum(df['new_consequents'].apply(lambda x: product in x))
            
            # Total separate purchases of this product
            total = antecedent_count + consequent_count
            separate_purchases[product] = total

        print("Separate purchases by product (across different transactions):")
        for product, count in separate_purchases.items():
            print(f"{product}: {count}")

        def labeling(s):
            if not s:
                return ''
            if len(s)==1:
                return next(iter(s))
            return ' + '.join(list(s))
        
        df['new_ants']=df['new_antecedents'].apply(labeling)

        df['new_cons']=df['new_consequents'].apply(labeling)

        products_double=['citrus fruit + root vegetables','root vegetables + citrus fruit','root vegetables + tropical fruit','tropical fruit + root vegetables','curd + yogurt','yogurt + curd']

        double_purchases={}

        for products in range(len(products_double)):
            x=df[df['new_ants'].isin([products_double[products]])].copy()

            y=df[df['new_cons'].isin([products_double[products]])].copy()

            total=len(x)+len(y)

            double_purchases[products_double[products]]=total
        
        for products,number in double_purchases.items():
            print(f'{products}:{number}')
            print(len(df)-number)


    except Exception as e:
        print(f'Error: {e}')

if __name__=='__main__':
    creating_contingency_table_values()