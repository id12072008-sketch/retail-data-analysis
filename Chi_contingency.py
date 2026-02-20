#Separate purchases by product (across different transactions):
#citrus fruit: 42
#root vegetable: 0
#tropical fruit: 74
#curd: 20
#yogurt: 124
#citrus fruit + root vegetables:2 <------------
#596
#root vegetables + citrus fruit:0
#598
#root vegetables + tropical fruit:4
#594
#tropical fruit + root vegetables:0
#598
#curd + yogurt:0
#598
#yogurt + curd:2
#596


from scipy.stats import chi2_contingency

contingency_table=[[[2,42],[0,596]],[[4,0],[74,594]],[[2,124],[20,596]]]

for i in range(len(contingency_table)):

    stat,p,dof,expected=chi2_contingency(contingency_table[i])

    print(f"Chi-Square Statistic: {stat}")
    print(f"P-Value: {p}")