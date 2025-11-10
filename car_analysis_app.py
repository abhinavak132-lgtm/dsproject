import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import seaborn as sns

class CarFeatureAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Indian Car Feature Popularity Analysis")
        self.root.geometry("1400x800")
        self.root.configure(bg="#f0f0f0")
        
        # Create dataset
        self.create_dataset()
        
        # Setup UI
        self.setup_ui()
        
    def create_dataset(self):
        """Create comprehensive Indian car dataset"""
        np.random.seed(42)
        
        brands = ['Maruti Suzuki', 'Hyundai', 'Tata', 'Mahindra', 'Kia', 'Honda', 'Toyota', 'MG']
        models = {
            'Maruti Suzuki': ['Swift', 'Baleno', 'Wagon R', 'Alto', 'Brezza', 'Ertiga'],
            'Hyundai': ['Creta', 'i20', 'Venue', 'Verna', 'Grand i10 Nios'],
            'Tata': ['Nexon', 'Punch', 'Altroz', 'Harrier', 'Safari'],
            'Mahindra': ['XUV700', 'Scorpio N', 'Thar', 'XUV300', 'Bolero'],
            'Kia': ['Seltos', 'Sonet', 'Carens', 'EV6'],
            'Honda': ['City', 'Amaze', 'Elevate', 'City Hybrid'],
            'Toyota': ['Fortuner', 'Innova Crysta', 'Glanza', 'Urban Cruiser Hyryder'],
            'MG': ['Astor', 'Hector', 'ZS EV', 'Gloster']
        }
        
        data = []
        for brand in brands:
            for model in models[brand]:
                num_variants = np.random.randint(3, 8)
                for _ in range(num_variants):
                    sunroof = np.random.choice([0, 1], p=[0.6, 0.4])
                    touchscreen = np.random.choice([0, 1], p=[0.2, 0.8])
                    auto_trans = np.random.choice([0, 1], p=[0.5, 0.5])
                    leather_seats = np.random.choice([0, 1], p=[0.7, 0.3])
                    alloy_wheels = np.random.choice([0, 1], p=[0.4, 0.6])
                    
                    base_price = np.random.randint(400000, 3000000)
                    feature_bonus = (sunroof * 80000 + touchscreen * 50000 + 
                                   auto_trans * 100000 + leather_seats * 60000 + 
                                   alloy_wheels * 30000)
                    price = base_price + feature_bonus
                    
                    sales = np.random.randint(500, 5000)
                    if sunroof:
                        sales = int(sales * 1.3)
                    if touchscreen:
                        sales = int(sales * 1.2)
                    if auto_trans:
                        sales = int(sales * 1.15)
                    
                    rating = round(3.5 + np.random.random() * 1.3 + 
                                 (sunroof * 0.2 + touchscreen * 0.15 + 
                                  auto_trans * 0.1 + leather_seats * 0.1), 1)
                    rating = min(rating, 5.0)
                    
                    data.append({
                        'Brand': brand,
                        'Model': model,
                        'Price_INR': price,
                        'Sunroof': sunroof,
                        'Touchscreen': touchscreen,
                        'Automatic_Transmission': auto_trans,
                        'Leather_Seats': leather_seats,
                        'Alloy_Wheels': alloy_wheels,
                        'Sales_Units': sales,
                        'Customer_Rating': rating
                    })
        
        self.df = pd.DataFrame(data)
        
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="🚗 Indian Car Feature Popularity Analysis",
                             font=("Arial", 20, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=15)
        
        # Main container
        main_container = tk.Frame(self.root, bg="#f0f0f0")
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 5), pady=0)
        
        control_label = tk.Label(left_panel, text="Analysis Controls", 
                                font=("Arial", 14, "bold"), bg="white")
        control_label.pack(pady=10)
        
        # Buttons
        buttons = [
            ("📊 Feature Popularity", self.show_feature_popularity),
            ("💰 Price Analysis", self.show_price_analysis),
            ("📈 Sales Correlation", self.show_sales_correlation),
            ("⭐ Rating Analysis", self.show_rating_analysis),
            ("🏆 Brand Comparison", self.show_brand_comparison),
            ("📋 Dataset Summary", self.show_summary),
            ("🔍 Feature Impact", self.show_feature_impact)
        ]
        
        for text, command in buttons:
            btn = tk.Button(left_panel, text=text, command=command, 
                          font=("Arial", 11), bg="#3498db", fg="white",
                          activebackground="#2980b9", relief=tk.RAISED,
                          borderwidth=2, width=20, height=2)
            btn.pack(pady=5, padx=10)
        
        # Export button
        export_btn = tk.Button(left_panel, text="💾 Export Data", 
                             command=self.export_data,
                             font=("Arial", 11), bg="#27ae60", fg="white",
                             activebackground="#229954", relief=tk.RAISED,
                             borderwidth=2, width=20, height=2)
        export_btn.pack(pady=5, padx=10)
        
        # Right panel - Display area
        right_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=0)
        
        self.display_frame = right_panel
        
        # Show welcome message
        self.show_welcome()
        
    def clear_display(self):
        """Clear the display frame"""
        for widget in self.display_frame.winfo_children():
            widget.destroy()
            
    def show_welcome(self):
        """Show welcome screen"""
        self.clear_display()
        
        welcome_text = f"""
        Welcome to Indian Car Feature Popularity Analysis System
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        
        📊 Dataset Overview:
        • Total Cars Analyzed: {len(self.df)}
        • Brands Covered: {self.df['Brand'].nunique()}
        • Price Range: ₹{self.df['Price_INR'].min():,.0f} - ₹{self.df['Price_INR'].max():,.0f}
        
        🎯 Available Features:
        • Sunroof
        • Touchscreen Infotainment
        • Automatic Transmission
        • Leather Seats
        • Alloy Wheels
        
        📈 Analysis Capabilities:
        ✓ Feature popularity trends
        ✓ Price impact analysis
        ✓ Sales correlation studies
        ✓ Customer rating insights
        ✓ Brand-wise comparisons
        
        👉 Select an analysis option from the left panel to begin!
        """
        
        text_widget = scrolledtext.ScrolledText(self.display_frame, wrap=tk.WORD,
                                               font=("Courier", 11), bg="#ecf0f1",
                                               relief=tk.FLAT, padx=20, pady=20)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(tk.END, welcome_text)
        text_widget.config(state=tk.DISABLED)
        
    def show_feature_popularity(self):
        """Display feature popularity analysis"""
        self.clear_display()
        
        fig = Figure(figsize=(12, 8), facecolor='white')
        
        # Calculate feature percentages
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        feature_labels = ['Sunroof', 'Touchscreen', 'Auto Transmission', 
                         'Leather Seats', 'Alloy Wheels']
        percentages = [self.df[f].sum() / len(self.df) * 100 for f in features]
        
        # Bar chart
        ax1 = fig.add_subplot(221)
        colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
        bars = ax1.bar(feature_labels, percentages, color=colors, alpha=0.7, edgecolor='black')
        ax1.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
        ax1.set_title('Feature Availability in Indian Cars', fontsize=12, fontweight='bold')
        ax1.set_ylim(0, 100)
        ax1.grid(axis='y', alpha=0.3)
        
        for bar, pct in zip(bars, percentages):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{pct:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Pie chart
        ax2 = fig.add_subplot(222)
        ax2.pie(percentages, labels=feature_labels, autopct='%1.1f%%',
               colors=colors, startangle=90, textprops={'fontsize': 10})
        ax2.set_title('Feature Distribution', fontsize=12, fontweight='bold')
        
        # Feature combinations
        ax3 = fig.add_subplot(223)
        self.df['Feature_Count'] = self.df[features].sum(axis=1)
        combo_counts = self.df['Feature_Count'].value_counts().sort_index()
        ax3.bar(combo_counts.index, combo_counts.values, color='#16a085', alpha=0.7, edgecolor='black')
        ax3.set_xlabel('Number of Features', fontsize=11, fontweight='bold')
        ax3.set_ylabel('Number of Cars', fontsize=11, fontweight='bold')
        ax3.set_title('Feature Combination Distribution', fontsize=12, fontweight='bold')
        ax3.grid(axis='y', alpha=0.3)
        
        # Top brands by features
        ax4 = fig.add_subplot(224)
        brand_features = self.df.groupby('Brand')[features].sum().sum(axis=1).sort_values(ascending=True)
        ax4.barh(brand_features.index, brand_features.values, color='#8e44ad', alpha=0.7, edgecolor='black')
        ax4.set_xlabel('Total Features Offered', fontsize=11, fontweight='bold')
        ax4.set_title('Brand-wise Feature Offerings', fontsize=12, fontweight='bold')
        ax4.grid(axis='x', alpha=0.3)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.display_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def show_price_analysis(self):
        """Display price analysis"""
        self.clear_display()
        
        fig = Figure(figsize=(12, 8), facecolor='white')
        
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        feature_labels = ['Sunroof', 'Touchscreen', 'Auto Trans', 
                         'Leather Seats', 'Alloy Wheels']
        
        # Average price with vs without features
        ax1 = fig.add_subplot(221)
        with_feature = []
        without_feature = []
        
        for f in features:
            with_feature.append(self.df[self.df[f] == 1]['Price_INR'].mean())
            without_feature.append(self.df[self.df[f] == 0]['Price_INR'].mean())
        
        x = np.arange(len(feature_labels))
        width = 0.35
        
        bars1 = ax1.bar(x - width/2, [p/100000 for p in with_feature], width, 
                       label='With Feature', color='#27ae60', alpha=0.7, edgecolor='black')
        bars2 = ax1.bar(x + width/2, [p/100000 for p in without_feature], width,
                       label='Without Feature', color='#e74c3c', alpha=0.7, edgecolor='black')
        
        ax1.set_ylabel('Average Price (₹ Lakhs)', fontsize=11, fontweight='bold')
        ax1.set_title('Price Impact of Features', fontsize=12, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(feature_labels)
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Price distribution by brand
        ax2 = fig.add_subplot(222)
        brand_prices = self.df.groupby('Brand')['Price_INR'].mean().sort_values(ascending=True)
        ax2.barh(brand_prices.index, brand_prices.values/100000, color='#3498db', alpha=0.7, edgecolor='black')
        ax2.set_xlabel('Average Price (₹ Lakhs)', fontsize=11, fontweight='bold')
        ax2.set_title('Average Price by Brand', fontsize=12, fontweight='bold')
        ax2.grid(axis='x', alpha=0.3)
        
        # Price vs Features scatter
        ax3 = fig.add_subplot(223)
        self.df['Feature_Count'] = self.df[features].sum(axis=1)
        scatter = ax3.scatter(self.df['Feature_Count'], self.df['Price_INR']/100000,
                            c=self.df['Sales_Units'], cmap='viridis', 
                            alpha=0.6, s=50, edgecolor='black', linewidth=0.5)
        ax3.set_xlabel('Number of Features', fontsize=11, fontweight='bold')
        ax3.set_ylabel('Price (₹ Lakhs)', fontsize=11, fontweight='bold')
        ax3.set_title('Price vs Feature Count', fontsize=12, fontweight='bold')
        ax3.grid(alpha=0.3)
        cbar = plt.colorbar(scatter, ax=ax3)
        cbar.set_label('Sales Units', fontsize=10)
        
        # Price range distribution
        ax4 = fig.add_subplot(224)
        ax4.hist(self.df['Price_INR']/100000, bins=20, color='#e67e22', 
                alpha=0.7, edgecolor='black')
        ax4.set_xlabel('Price (₹ Lakhs)', fontsize=11, fontweight='bold')
        ax4.set_ylabel('Frequency', fontsize=11, fontweight='bold')
        ax4.set_title('Price Distribution', fontsize=12, fontweight='bold')
        ax4.grid(axis='y', alpha=0.3)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.display_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def show_sales_correlation(self):
        """Display sales correlation analysis"""
        self.clear_display()
        
        fig = Figure(figsize=(12, 8), facecolor='white')
        
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        feature_labels = ['Sunroof', 'Touchscreen', 'Auto Trans', 
                         'Leather Seats', 'Alloy Wheels']
        
        # Average sales with vs without features
        ax1 = fig.add_subplot(221)
        with_sales = []
        without_sales = []
        
        for f in features:
            with_sales.append(self.df[self.df[f] == 1]['Sales_Units'].mean())
            without_sales.append(self.df[self.df[f] == 0]['Sales_Units'].mean())
        
        x = np.arange(len(feature_labels))
        width = 0.35
        
        ax1.bar(x - width/2, with_sales, width, label='With Feature', 
               color='#2ecc71', alpha=0.7, edgecolor='black')
        ax1.bar(x + width/2, without_sales, width, label='Without Feature',
               color='#e74c3c', alpha=0.7, edgecolor='black')
        
        ax1.set_ylabel('Average Sales Units', fontsize=11, fontweight='bold')
        ax1.set_title('Sales Impact of Features', fontsize=12, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(feature_labels)
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Correlation heatmap
        ax2 = fig.add_subplot(222)
        corr_data = self.df[features + ['Sales_Units', 'Price_INR', 'Customer_Rating']]
        corr_matrix = corr_data.corr()
        
        im = ax2.imshow(corr_matrix, cmap='RdYlGn', aspect='auto', vmin=-1, vmax=1)
        ax2.set_xticks(np.arange(len(corr_matrix.columns)))
        ax2.set_yticks(np.arange(len(corr_matrix.columns)))
        ax2.set_xticklabels(['SR', 'TS', 'AT', 'LS', 'AW', 'Sales', 'Price', 'Rating'], fontsize=9)
        ax2.set_yticklabels(['SR', 'TS', 'AT', 'LS', 'AW', 'Sales', 'Price', 'Rating'], fontsize=9)
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
        ax2.set_title('Feature Correlation Heatmap', fontsize=12, fontweight='bold')
        
        for i in range(len(corr_matrix)):
            for j in range(len(corr_matrix)):
                text = ax2.text(j, i, f'{corr_matrix.iloc[i, j]:.2f}',
                              ha="center", va="center", color="black", fontsize=8)
        
        # Top selling models
        ax3 = fig.add_subplot(223)
        top_sales = self.df.nlargest(10, 'Sales_Units')[['Model', 'Brand', 'Sales_Units']]
        top_sales['Label'] = top_sales['Brand'] + '\n' + top_sales['Model']
        
        bars = ax3.barh(range(len(top_sales)), top_sales['Sales_Units'], 
                       color='#9b59b6', alpha=0.7, edgecolor='black')
        ax3.set_yticks(range(len(top_sales)))
        ax3.set_yticklabels(top_sales['Label'].values, fontsize=8)
        ax3.set_xlabel('Sales Units', fontsize=11, fontweight='bold')
        ax3.set_title('Top 10 Selling Models', fontsize=12, fontweight='bold')
        ax3.grid(axis='x', alpha=0.3)
        
        # Sales by brand
        ax4 = fig.add_subplot(224)
        brand_sales = self.df.groupby('Brand')['Sales_Units'].sum().sort_values(ascending=True)
        ax4.barh(brand_sales.index, brand_sales.values, color='#f39c12', alpha=0.7, edgecolor='black')
        ax4.set_xlabel('Total Sales Units', fontsize=11, fontweight='bold')
        ax4.set_title('Total Sales by Brand', fontsize=12, fontweight='bold')
        ax4.grid(axis='x', alpha=0.3)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.display_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def show_rating_analysis(self):
        """Display rating analysis"""
        self.clear_display()
        
        fig = Figure(figsize=(12, 8), facecolor='white')
        
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        feature_labels = ['Sunroof', 'Touchscreen', 'Auto Trans', 
                         'Leather Seats', 'Alloy Wheels']
        
        # Average rating with vs without features
        ax1 = fig.add_subplot(221)
        with_rating = []
        without_rating = []
        
        for f in features:
            with_rating.append(self.df[self.df[f] == 1]['Customer_Rating'].mean())
            without_rating.append(self.df[self.df[f] == 0]['Customer_Rating'].mean())
        
        x = np.arange(len(feature_labels))
        width = 0.35
        
        ax1.bar(x - width/2, with_rating, width, label='With Feature',
               color='#f39c12', alpha=0.7, edgecolor='black')
        ax1.bar(x + width/2, without_rating, width, label='Without Feature',
               color='#95a5a6', alpha=0.7, edgecolor='black')
        
        ax1.set_ylabel('Average Rating', fontsize=11, fontweight='bold')
        ax1.set_title('Rating Impact of Features', fontsize=12, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(feature_labels)
        ax1.set_ylim(3, 5)
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Rating distribution
        ax2 = fig.add_subplot(222)
        ax2.hist(self.df['Customer_Rating'], bins=15, color='#1abc9c', 
                alpha=0.7, edgecolor='black')
        ax2.set_xlabel('Customer Rating', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Frequency', fontsize=11, fontweight='bold')
        ax2.set_title('Rating Distribution', fontsize=12, fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        
        # Top rated models
        ax3 = fig.add_subplot(223)
        top_rated = self.df.nlargest(10, 'Customer_Rating')[['Model', 'Brand', 'Customer_Rating']]
        top_rated['Label'] = top_rated['Brand'] + '\n' + top_rated['Model']
        
        bars = ax3.barh(range(len(top_rated)), top_rated['Customer_Rating'],
                       color='#e74c3c', alpha=0.7, edgecolor='black')
        ax3.set_yticks(range(len(top_rated)))
        ax3.set_yticklabels(top_rated['Label'].values, fontsize=8)
        ax3.set_xlabel('Customer Rating', fontsize=11, fontweight='bold')
        ax3.set_title('Top 10 Rated Models', fontsize=12, fontweight='bold')
        ax3.set_xlim(3, 5)
        ax3.grid(axis='x', alpha=0.3)
        
        # Brand average ratings
        ax4 = fig.add_subplot(224)
        brand_ratings = self.df.groupby('Brand')['Customer_Rating'].mean().sort_values(ascending=True)
        colors_brand = plt.cm.Set3(np.linspace(0, 1, len(brand_ratings)))
        ax4.barh(brand_ratings.index, brand_ratings.values, color=colors_brand, 
                alpha=0.7, edgecolor='black')
        ax4.set_xlabel('Average Rating', fontsize=11, fontweight='bold')
        ax4.set_title('Average Rating by Brand', fontsize=12, fontweight='bold')
        ax4.set_xlim(3, 5)
        ax4.grid(axis='x', alpha=0.3)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.display_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def show_brand_comparison(self):
        """Display brand comparison"""
        self.clear_display()
        
        fig = Figure(figsize=(12, 8), facecolor='white')
        
        # Brand market share
        ax1 = fig.add_subplot(221)
        brand_counts = self.df['Brand'].value_counts()
        colors = plt.cm.Set3(np.linspace(0, 1, len(brand_counts)))
        ax1.pie(brand_counts.values, labels=brand_counts.index, autopct='%1.1f%%',
               colors=colors, startangle=90, textprops={'fontsize': 9})
        ax1.set_title('Brand Market Share (by Models)', fontsize=12, fontweight='bold')
        
        # Brand comparison metrics
        ax2 = fig.add_subplot(222)
        brand_metrics = self.df.groupby('Brand').agg({
            'Price_INR': 'mean',
            'Sales_Units': 'mean',
            'Customer_Rating': 'mean'
        }).round(2)
        
        x = np.arange(len(brand_metrics))
        width = 0.25
        
        ax2_twin1 = ax2.twinx()
        ax2_twin2 = ax2.twinx()
        ax2_twin2.spines['right'].set_position(('outward', 60))
        
        p1 = ax2.bar(x - width, brand_metrics['Price_INR']/100000, width, 
                    label='Avg Price (L)', color='#3498db', alpha=0.7, edgecolor='black')
        p2 = ax2_twin1.bar(x, brand_metrics['Sales_Units'], width,
                          label='Avg Sales', color='#2ecc71', alpha=0.7, edgecolor='black')
        p3 = ax2_twin2.bar(x + width, brand_metrics['Customer_Rating'], width,
                          label='Avg Rating', color='#e74c3c', alpha=0.7, edgecolor='black')
        
        ax2.set_xlabel('Brand', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Avg Price (₹ Lakhs)', fontsize=10, fontweight='bold', color='#3498db')
        ax2_twin1.set_ylabel('Avg Sales', fontsize=10, fontweight='bold', color='#2ecc71')
        ax2_twin2.set_ylabel('Avg Rating', fontsize=10, fontweight='bold', color='#e74c3c')
        
        ax2.set_xticks(x)
        ax2.set_xticklabels(brand_metrics.index, fontsize=8)
        ax2.set_title('Brand Comparison Metrics', fontsize=12, fontweight='bold')
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        ax2.tick_params(axis='y', labelcolor='#3498db')
        ax2_twin1.tick_params(axis='y', labelcolor='#2ecc71')
        ax2_twin2.tick_params(axis='y', labelcolor='#e74c3c')
        
        # Feature adoption by brand
        ax3 = fig.add_subplot(223)
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        brand_features = self.df.groupby('Brand')[features].mean() * 100
        
        brands_list = brand_features.index.tolist()
        x_pos = np.arange(len(brands_list))
        
        bottom = np.zeros(len(brands_list))
        colors_feat = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
        
        for i, feat in enumerate(['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                                 'Leather_Seats', 'Alloy_Wheels']):
            ax3.bar(x_pos, brand_features[feat], bottom=bottom, 
                   label=feat.replace('_', ' '), color=colors_feat[i], 
                   alpha=0.8, edgecolor='black', linewidth=0.5)
            bottom += brand_features[feat]
        
        ax3.set_ylabel('Feature Adoption (%)', fontsize=11, fontweight='bold')
        ax3.set_title('Feature Adoption by Brand', fontsize=12, fontweight='bold')
        ax3.set_xticks(x_pos)
        ax3.set_xticklabels(brands_list, fontsize=8)
        ax3.legend(fontsize=8, loc='upper left')
        ax3.grid(axis='y', alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Price range by brand
        ax4 = fig.add_subplot(224)
        brand_list = self.df['Brand'].unique()
        positions = range(len(brand_list))
        
        bp = ax4.boxplot([self.df[self.df['Brand'] == brand]['Price_INR'].values/100000 
                          for brand in brand_list],
                         positions=positions, patch_artist=True,
                         boxprops=dict(facecolor='lightblue', alpha=0.7),
                         medianprops=dict(color='red', linewidth=2))
        
        ax4.set_ylabel('Price (₹ Lakhs)', fontsize=11, fontweight='bold')
        ax4.set_title('Price Range Distribution by Brand', fontsize=12, fontweight='bold')
        ax4.set_xticks(positions)
        ax4.set_xticklabels(brand_list, fontsize=8)
        ax4.grid(axis='y', alpha=0.3)
        plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.display_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def show_feature_impact(self):
        """Display feature impact analysis"""
        self.clear_display()
        
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        
        impact_text = """
        ═══════════════════════════════════════════════════════════════════
                        FEATURE IMPACT ANALYSIS REPORT
        ═══════════════════════════════════════════════════════════════════
        
"""
        
        for i, feature in enumerate(features):
            feature_name = feature.replace('_', ' ')
            
            with_feature = self.df[self.df[feature] == 1]
            without_feature = self.df[self.df[feature] == 0]
            
            prevalence = (len(with_feature) / len(self.df)) * 100
            
            price_with = with_feature['Price_INR'].mean()
            price_without = without_feature['Price_INR'].mean()
            price_impact = ((price_with - price_without) / price_without) * 100
            
            sales_with = with_feature['Sales_Units'].mean()
            sales_without = without_feature['Sales_Units'].mean()
            sales_impact = ((sales_with - sales_without) / sales_without) * 100
            
            rating_with = with_feature['Customer_Rating'].mean()
            rating_without = without_feature['Customer_Rating'].mean()
            rating_impact = rating_with - rating_without
            
            impact_text += f"""
        {'─' * 67}
        📊 FEATURE: {feature_name.upper()}
        {'─' * 67}
        
        Market Presence:
            • Availability: {prevalence:.1f}% of all car variants
            • Total Cars with Feature: {len(with_feature)} variants
            • Total Cars without Feature: {len(without_feature)} variants
        
        Price Impact:
            • Average Price WITH {feature_name}: ₹{price_with:,.0f}
            • Average Price WITHOUT {feature_name}: ₹{price_without:,.0f}
            • Price Premium: {price_impact:+.1f}% ({'+' if price_impact > 0 else ''}₹{price_with-price_without:,.0f})
        
        Sales Impact:
            • Average Sales WITH {feature_name}: {sales_with:.0f} units
            • Average Sales WITHOUT {feature_name}: {sales_without:.0f} units
            • Sales Boost: {sales_impact:+.1f}% ({'+' if sales_impact > 0 else ''}{sales_with-sales_without:.0f} units)
        
        Customer Satisfaction:
            • Average Rating WITH {feature_name}: {rating_with:.2f}/5.0 ⭐
            • Average Rating WITHOUT {feature_name}: {rating_without:.2f}/5.0 ⭐
            • Rating Improvement: {rating_impact:+.2f} stars
        
        Value Assessment:
            • ROI Indicator: {'HIGH ✅' if sales_impact > 15 else 'MEDIUM 🔶' if sales_impact > 0 else 'LOW ⚠️'}
            • Customer Preference: {'STRONG 💚' if rating_impact > 0.15 else 'MODERATE 💛' if rating_impact > 0 else 'NEUTRAL 🤍'}
            • Market Positioning: {'PREMIUM 👑' if price_impact > 20 else 'MID-RANGE 📊' if price_impact > 10 else 'BUDGET-FRIENDLY 💰'}
        
"""
        
        impact_text += f"""
        {'═' * 67}
                            OVERALL INSIGHTS
        {'═' * 67}
        
        💡 KEY FINDINGS:
        
        1. Most Popular Feature: {self.df[features].sum().idxmax().replace('_', ' ')}
           ({self.df[features].sum().max() / len(self.df) * 100:.1f}% adoption rate)
        
        2. Highest Price Impact: {features[np.argmax([((self.df[self.df[f]==1]['Price_INR'].mean() - 
                                                         self.df[self.df[f]==0]['Price_INR'].mean()) / 
                                                        self.df[self.df[f]==0]['Price_INR'].mean()) * 100 
                                                       for f in features])].replace('_', ' ')}
        
        3. Best Sales Booster: {features[np.argmax([((self.df[self.df[f]==1]['Sales_Units'].mean() - 
                                                       self.df[self.df[f]==0]['Sales_Units'].mean()) / 
                                                      self.df[self.df[f]==0]['Sales_Units'].mean()) * 100 
                                                     for f in features])].replace('_', ' ')}
        
        4. Top Rating Enhancer: {features[np.argmax([self.df[self.df[f]==1]['Customer_Rating'].mean() - 
                                                      self.df[self.df[f]==0]['Customer_Rating'].mean() 
                                                      for f in features])].replace('_', ' ')}
        
        📈 RECOMMENDATIONS:
        
        • For Maximum Sales: Focus on features with highest sales impact
        • For Premium Positioning: Bundle top price-impact features
        • For Customer Satisfaction: Prioritize rating-enhancing features
        • For Market Coverage: Balance between popular and niche features
        
        {'═' * 67}
        Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        {'═' * 67}
"""
        
        text_widget = scrolledtext.ScrolledText(self.display_frame, wrap=tk.WORD,
                                               font=("Courier New", 10), bg="#f8f9fa",
                                               relief=tk.FLAT, padx=15, pady=15)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(tk.END, impact_text)
        text_widget.config(state=tk.DISABLED)
        
    def show_summary(self):
        """Display dataset summary"""
        self.clear_display()
        
        features = ['Sunroof', 'Touchscreen', 'Automatic_Transmission', 
                   'Leather_Seats', 'Alloy_Wheels']
        
        summary_text = f"""
        ═══════════════════════════════════════════════════════════════════
                    INDIAN CAR MARKET - DATASET SUMMARY
        ═══════════════════════════════════════════════════════════════════
        
        📊 DATASET OVERVIEW
        {'─' * 67}
        Total Variants Analyzed: {len(self.df)}
        Number of Brands: {self.df['Brand'].nunique()}
        Number of Models: {self.df['Model'].nunique()}
        Analysis Date: {datetime.now().strftime('%Y-%m-%d')}
        
        
        💰 PRICE STATISTICS (INR)
        {'─' * 67}
        Minimum Price: ₹{self.df['Price_INR'].min():,.0f}
        Maximum Price: ₹{self.df['Price_INR'].max():,.0f}
        Average Price: ₹{self.df['Price_INR'].mean():,.0f}
        Median Price: ₹{self.df['Price_INR'].median():,.0f}
        Standard Deviation: ₹{self.df['Price_INR'].std():,.0f}
        
        Price Quartiles:
            • 25th Percentile (Q1): ₹{self.df['Price_INR'].quantile(0.25):,.0f}
            • 50th Percentile (Q2): ₹{self.df['Price_INR'].quantile(0.50):,.0f}
            • 75th Percentile (Q3): ₹{self.df['Price_INR'].quantile(0.75):,.0f}
        
        
        📈 SALES STATISTICS
        {'─' * 67}
        Total Sales (All Variants): {self.df['Sales_Units'].sum():,} units
        Average Sales per Variant: {self.df['Sales_Units'].mean():.0f} units
        Highest Selling Variant: {self.df.loc[self.df['Sales_Units'].idxmax(), 'Model']} 
                                 ({self.df['Sales_Units'].max():,} units)
        Lowest Selling Variant: {self.df.loc[self.df['Sales_Units'].idxmin(), 'Model']} 
                                ({self.df['Sales_Units'].min():,} units)
        
        
        ⭐ CUSTOMER RATING STATISTICS
        {'─' * 67}
        Average Rating: {self.df['Customer_Rating'].mean():.2f}/5.0
        Median Rating: {self.df['Customer_Rating'].median():.2f}/5.0
        Highest Rating: {self.df['Customer_Rating'].max():.1f}/5.0
        Lowest Rating: {self.df['Customer_Rating'].min():.1f}/5.0
        Standard Deviation: {self.df['Customer_Rating'].std():.2f}
        
        Rating Distribution:
            • 4.5+ stars: {len(self.df[self.df['Customer_Rating'] >= 4.5])} variants ({len(self.df[self.df['Customer_Rating'] >= 4.5])/len(self.df)*100:.1f}%)
            • 4.0-4.4 stars: {len(self.df[(self.df['Customer_Rating'] >= 4.0) & (self.df['Customer_Rating'] < 4.5)])} variants ({len(self.df[(self.df['Customer_Rating'] >= 4.0) & (self.df['Customer_Rating'] < 4.5)])/len(self.df)*100:.1f}%)
            • 3.5-3.9 stars: {len(self.df[(self.df['Customer_Rating'] >= 3.5) & (self.df['Customer_Rating'] < 4.0)])} variants ({len(self.df[(self.df['Customer_Rating'] >= 3.5) & (self.df['Customer_Rating'] < 4.0)])/len(self.df)*100:.1f}%)
            • Below 3.5: {len(self.df[self.df['Customer_Rating'] < 3.5])} variants ({len(self.df[self.df['Customer_Rating'] < 3.5])/len(self.df)*100:.1f}%)
        
        
        🎯 FEATURE AVAILABILITY
        {'─' * 67}
        Sunroof: {self.df['Sunroof'].sum()} variants ({self.df['Sunroof'].sum()/len(self.df)*100:.1f}%)
        Touchscreen: {self.df['Touchscreen'].sum()} variants ({self.df['Touchscreen'].sum()/len(self.df)*100:.1f}%)
        Automatic Transmission: {self.df['Automatic_Transmission'].sum()} variants ({self.df['Automatic_Transmission'].sum()/len(self.df)*100:.1f}%)
        Leather Seats: {self.df['Leather_Seats'].sum()} variants ({self.df['Leather_Seats'].sum()/len(self.df)*100:.1f}%)
        Alloy Wheels: {self.df['Alloy_Wheels'].sum()} variants ({self.df['Alloy_Wheels'].sum()/len(self.df)*100:.1f}%)
        
        
        🏢 BRAND DISTRIBUTION
        {'─' * 67}
"""
        
        for brand in self.df['Brand'].value_counts().index:
            count = len(self.df[self.df['Brand'] == brand])
            percentage = (count / len(self.df)) * 100
            avg_price = self.df[self.df['Brand'] == brand]['Price_INR'].mean()
            summary_text += f"        {brand:20s}: {count:3d} variants ({percentage:5.1f}%) | Avg: ₹{avg_price:,.0f}\n"
        
        summary_text += f"""
        
        🏆 TOP PERFORMERS
        {'─' * 67}
        
        Most Expensive Variant:
            • {self.df.loc[self.df['Price_INR'].idxmax(), 'Brand']} {self.df.loc[self.df['Price_INR'].idxmax(), 'Model']}
            • Price: ₹{self.df['Price_INR'].max():,.0f}
        
        Best Value (Sales/Price Ratio):
            • {self.df.loc[(self.df['Sales_Units'] / self.df['Price_INR']).idxmax(), 'Brand']} {self.df.loc[(self.df['Sales_Units'] / self.df['Price_INR']).idxmax(), 'Model']}
        
        Most Featured Variant:
            • {self.df.loc[self.df[features].sum(axis=1).idxmax(), 'Brand']} {self.df.loc[self.df[features].sum(axis=1).idxmax(), 'Model']}
            • Features: {self.df[features].sum(axis=1).max()}/5
        
        
        💡 MARKET INSIGHTS
        {'─' * 67}
        • {(self.df['Price_INR'] < 1000000).sum()} variants priced below ₹10 Lakhs (Budget Segment)
        • {((self.df['Price_INR'] >= 1000000) & (self.df['Price_INR'] < 2000000)).sum()} variants between ₹10-20 Lakhs (Mid-Range)
        • {(self.df['Price_INR'] >= 2000000).sum()} variants above ₹20 Lakhs (Premium Segment)
        
        • Feature-rich variants (3+ features): {(self.df[features].sum(axis=1) >= 3).sum()} ({(self.df[features].sum(axis=1) >= 3).sum()/len(self.df)*100:.1f}%)
        • Basic variants (0-2 features): {(self.df[features].sum(axis=1) < 3).sum()} ({(self.df[features].sum(axis=1) < 3).sum()/len(self.df)*100:.1f}%)
        
        
        ═══════════════════════════════════════════════════════════════════
                        End of Summary Report
        ═══════════════════════════════════════════════════════════════════
"""
        
        text_widget = scrolledtext.ScrolledText(self.display_frame, wrap=tk.WORD,
                                               font=("Courier New", 10), bg="#f8f9fa",
                                               relief=tk.FLAT, padx=15, pady=15)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(tk.END, summary_text)
        text_widget.config(state=tk.DISABLED)
        
    def export_data(self):
        """Export dataset to CSV"""
        try:
            filename = f"indian_car_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            self.df.to_csv(filename, index=False)
            messagebox.showinfo("Export Successful", 
                              f"Data exported successfully to:\n{filename}\n\n"
                              f"Total records: {len(self.df)}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Error exporting data:\n{str(e)}")

def main():
    root = tk.Tk()
    app = CarFeatureAnalysisApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()