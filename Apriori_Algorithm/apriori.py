import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
from datetime import datetime
import os
import mysql.connector

class MarketBasketAnalyzer:
    def __init__(self, host="localhost", user="root", password="", database="db_market_basket_analysis"):
        self.db_params = {
            "host": host,
            "user": user,
            "password": password,
            "database": database
        }
        self.create_output_folder()

    def create_output_folder(self):
        """Create a folder for output files with timestamp."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_folder = f"market_analysis_results_{timestamp}"
        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)

    def connect_to_database(self):
        """Establish database connection."""
        print("\n1. CONNECTING TO DATABASE...")
        return mysql.connector.connect(**self.db_params)

    def fetch_transaction_data(self, connection):
        """Fetch and prepare transaction data using productName."""
        print("\n2. FETCHING TRANSACTION DATA...")
        query = """
        SELECT 
            ttf.TransactionID,
            GROUP_CONCAT(DISTINCT p.productName ORDER BY p.productName) AS Itemset
        FROM Transaction_item_fact ttf
        JOIN product_dim p ON ttf.ProductID = p.productID
        GROUP BY ttf.TransactionID;
        """
        cursor = connection.cursor()
        cursor.execute(query)
        transactions = cursor.fetchall()
        cursor.close()
        
        df = pd.DataFrame(transactions, columns=["TransactionID", "Itemset"])
        print(f"✓ Retrieved {len(df)} transactions")
        return df

    def encode_itemsets(self, df):
        """Convert itemsets into one-hot encoding format."""
        # Convert string of items to list and clean the data
        transactions = [
            [item.strip() for item in transaction.split(',')]
            for transaction in df['Itemset']
        ]
        
        # Initialize TransactionEncoder
        te = TransactionEncoder()
        te_ary = te.fit(transactions).transform(transactions)
        
        # Convert to DataFrame
        return pd.DataFrame(te_ary, columns=te.columns_)

    def analyze_transaction_patterns(self, df, min_support=0.01, min_confidence=0.1, min_lift=1.0):
        """Analyze transaction patterns using Apriori and generate association rules."""
        print("\n3. ANALYZING PATTERNS...")
        
        try:
            # Generate frequent itemsets
            frequent_itemsets = apriori(df, 
                                    min_support=min_support, 
                                    use_colnames=True)
            
            if frequent_itemsets.empty:
                print("❌ No frequent itemsets found! Try lowering the support threshold.")
                return pd.DataFrame(), pd.DataFrame()
            
            # Count number of itemsets for the num_itemsets parameter
            num_itemsets = len(frequent_itemsets)
            
            # Generate association rules with the required num_itemsets parameter
            rules = association_rules(frequent_itemsets, 
                                    metric="confidence",
                                    min_threshold=min_confidence,
                                    num_itemsets=num_itemsets)  # Added this parameter
            
            # Filter rules based on lift
            rules = rules[rules['lift'] >= min_lift]
            
            print(f"✓ Found {len(frequent_itemsets)} frequent itemsets")
            print(f"✓ Generated {len(rules)} association rules")
            
            return frequent_itemsets, rules
        
        except Exception as e:
            print(f"❌ Error in pattern analysis: {str(e)}")
            return pd.DataFrame(), pd.DataFrame()

    def plot_item_frequency(self, df):
        """Create item frequency bar chart."""
        try:
            # Count item frequencies
            item_counts = {}
            for items in df['Itemset']:
                for item in items.split(','):
                    item = item.strip()
                    item_counts[item] = item_counts.get(item, 0) + 1

            # Sort items by frequency
            sorted_items = sorted(item_counts.items(), key=lambda x: x[1], reverse=True)
            items = [x[0] for x in sorted_items]
            counts = [x[1] for x in sorted_items]

            # Create plot
            plt.figure(figsize=(12, 6))
            bars = plt.bar(items, counts)
            plt.title('Product Name Frequency', pad=20)
            plt.xlabel('Product Name')
            plt.ylabel('Number of Transactions')
            plt.xticks(rotation=45, ha='right')

            # Add value labels
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}',
                        ha='center', va='bottom')

            plt.tight_layout()
            plt.savefig(f"{self.output_folder}/1_product_name_frequency.png")
            plt.close()
            print("✓ Created product name frequency plot")
            
        except Exception as e:
            print(f"Warning: Could not create product name frequency plot: {str(e)}")

    def plot_item_combinations_matrix(self, df):
        """Create item combination matrix visualization."""
        try:
            # Get unique items
            unique_items = sorted(list(set([item.strip() 
                                          for items in df['Itemset'].str.split(',') 
                                          for item in items])))

            # Create empty matrix
            matrix_size = len(unique_items)
            combination_matrix = np.zeros((matrix_size, matrix_size))

            # Fill matrix
            for items in df['Itemset']:
                item_list = [item.strip() for item in items.split(',')]
                for i, item1 in enumerate(unique_items):
                    for j, item2 in enumerate(unique_items):
                        if item1 in item_list and item2 in item_list:
                            combination_matrix[i, j] += 1

            # Create heatmap
            plt.figure(figsize=(12, 10))
            sns.heatmap(combination_matrix, 
                       xticklabels=unique_items,
                       yticklabels=unique_items,
                       annot=True,
                       fmt='g',
                       cmap='YlOrRd')

            plt.title('Item Combination Frequency Matrix')
            plt.xticks(rotation=45, ha='right')
            plt.yticks(rotation=0)
            plt.tight_layout()
            plt.savefig(f"{self.output_folder}/2_item_combinations.png")
            plt.close()
            print("✓ Created item combinations matrix")
                                  
        except Exception as e:
            print(f"Warning: Could not create combinations matrix: {str(e)}")

    def plot_association_rules(self, rules):
        """Create a scatter plot of association rules based on confidence and lift."""
        try:
            if not rules.empty:
                plt.figure(figsize=(10, 6))
                plt.scatter(rules['confidence'], rules['lift'], 
                          alpha=0.5, s=rules['support']*1000)
                plt.xlabel('Confidence')
                plt.ylabel('Lift')
                plt.title('Association Rules (bubble size = support)')

                # Add annotations for strong rules
                for idx, rule in rules.iterrows():
                    if rule['lift'] > 1.5 or rule['confidence'] > 0.75:
                        antecedents = ','.join(list(rule['antecedents']))
                        consequents = ','.join(list(rule['consequents']))
                        plt.annotate(f'{antecedents} => {consequents}', 
                                   (rule['confidence'], rule['lift']))
                
                plt.tight_layout()
                plt.savefig(f"{self.output_folder}/3_association_rules_plot.png")
                plt.close()
                print("✓ Created association rules plot")
                
        except Exception as e:
            print(f"Warning: Could not visualize association rules: {str(e)}")

    def create_summary_report(self, df, frequent_itemsets, rules):
        """Create summary report for the analysis."""
        try:
            total_transactions = len(df)
            with open(f"{self.output_folder}/summary_report.txt", 'w', encoding='utf-8') as f:
                f.write("MARKET BASKET ANALYSIS SUMMARY REPORT\n")
                f.write("===================================\n\n")
                f.write(f"Total Transactions: {total_transactions}\n\n")
                
                f.write("FREQUENT ITEMSETS:\n")
                f.write("==================\n")
                f.write(frequent_itemsets.to_string())
                
                f.write("\n\nASSOCIATION RULES:\n")
                f.write("==================\n")
                if not rules.empty:
                    # Sort rules by lift for better readability
                    sorted_rules = rules.sort_values('lift', ascending=False)
                    for idx, rule in sorted_rules.iterrows():
                        antecedents = ','.join(list(rule['antecedents']))
                        consequents = ','.join(list(rule['consequents']))
                        f.write(f"\nRule {idx + 1}:")
                        f.write(f"\nIF customer buys: {antecedents}")
                        f.write(f"\nTHEY are likely to buy: {consequents}")
                        f.write(f"\nConfidence: {rule['confidence']:.2f}")
                        f.write(f"\nLift: {rule['lift']:.2f}")
                        f.write(f"\nSupport: {rule['support']:.2f}")
                        f.write("\n" + "-"*50)
                else:
                    f.write("\nNo significant association rules found.")

        except Exception as e:
            print(f"Warning: Could not create summary report: {str(e)}")

    def run_analysis(self, min_support=0.01, min_confidence=0.1, min_lift=1.0):
        """Run the full analysis process with adjusted thresholds."""
        connection = None
        try:
            connection = self.connect_to_database()
            df = self.fetch_transaction_data(connection)
            
            # Encode the itemsets
            encoded_df = self.encode_itemsets(df)
            
            # Analyze patterns with adjusted thresholds
            frequent_itemsets, rules = self.analyze_transaction_patterns(
                encoded_df, 
                min_support=min_support,
                min_confidence=min_confidence,
                min_lift=min_lift
            )
            
            if not frequent_itemsets.empty:
                # Generate visualizations and reports
                self.plot_item_frequency(df)
                self.plot_item_combinations_matrix(df)
                if not rules.empty:
                    self.plot_association_rules(rules)
                self.create_summary_report(df, frequent_itemsets, rules)
                print("\n✓ Analysis completed successfully!")
            else:
                print("\n❌ No significant patterns found. Try adjusting the thresholds.")
                
        except Exception as e:
            print(f"❌ Error during analysis: {str(e)}")
        finally:
            if connection:
                connection.close()
                print("✓ Database connection closed")

if __name__ == "__main__":
    analyzer = MarketBasketAnalyzer()
    # Using very low thresholds to ensure we catch patterns in the data
    analyzer.run_analysis(
        min_support=0.005,    # 0.5% support threshold
        min_confidence=0.05,  # 5% confidence threshold
        min_lift=1.0          # Minimum lift of 1.0
    )