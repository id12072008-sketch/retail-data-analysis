import matplotlib.pyplot as plt
import ast
import pandas

def creating_table():

    try:

        filepath='Dataset_for_table.csv'

        df=pandas.read_csv(filepath)

        def parse(s):
            # Safely parse a string representation of a collection into a set
            if not isinstance(s, str):
                return set()
            try:
                start = s.find("{")
                end = s.rfind("}")
                if start == -1 or end == -1:
                    # try to parse the whole string if braces are not present
                    parsed = ast.literal_eval(s)
                else:
                    substr = s[start:end+1]
                    parsed = ast.literal_eval(substr)

                if isinstance(parsed, (list, tuple, set, frozenset)):
                    return set(parsed)
                # single value -> return as single-element set
                return {str(parsed)}
            except Exception:
                return set()
            
        df['new_antecedents']=df['antecedents'].apply(parse)

        df['new_consequents']=df['consequents'].apply(parse)

        def labeling(s):
            # Convert a set to a readable label string
            if not s:
                return ''
            if len(s) == 1:
                return next(iter(s))
            return ' + '.join(sorted(map(str, s)))
            
        df['first purchased products']=df['new_antecedents'].apply(labeling)

        df['purchased products afterwards']=df['new_consequents'].apply(labeling)

        #print(df['new_cons'].head(10))

        dataset=df[['first purchased products','purchased products afterwards','lift','confidence']].head(3)

        fig,ax=plt.subplots(figsize=(10,10))

        ax.axis('off')

        table=ax.table(cellLoc='center',
                       loc='center',
                       cellText=dataset.values,
                       colLabels=dataset.columns
                       )
        
        table.auto_set_column_width(col=list(range(len(dataset.columns))))

        table.set_fontsize(10)

        plt.show()

    except Exception as e:
        print(f'Error: {e}')

if __name__=='__main__':
    creating_table()