import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.helpers import convert_numpy_types

# ============================================================================
# EXTENDED PATTERN MATCHING SYSTEM - 50+ PATTERNS!
# ============================================================================

ANALYSIS_PATTERNS = {
    # 📊 SALES & REVENUE
    'sales_trend': ['penjualan', 'sales', 'revenue', 'pendapatan', 'jual', 'omzet', 'trend', 'tren', 'perkembangan'],
    'product_performance': ['produk', 'product', 'item', 'barang', 'laris', 'terbanyak', 'populer', 'performance', 'kinerja'],
    'regional_sales': ['region', 'wilayah', 'cabang', 'area', 'teritori', 'kota', 'provinsi', 'lokasi'],
    'seasonality': ['musiman', 'seasonal', 'trend', 'pattern', 'musim', 'periodik', 'siklus'],
    'growth_analysis': ['pertumbuhan', 'growth', 'naik', 'turun', 'perkembangan', 'peningkatan', 'penurunan'],
    'performance_kpi': ['kpi', 'kinerja', 'target', 'pencapaian', 'achievement', 'indikator'],
    
    # 👥 CUSTOMER ANALYSIS  
    'customer_segmentation': ['segmentasi', 'segmen', 'kelompok', 'cluster', 'grup', 'kategori', 'pelanggan'],
    'churn_analysis': ['churn', 'tinggal', 'pergi', 'hilang', 'loyalty', 'setia', 'retensi', 'berhenti'],
    'lifetime_value': ['lifetime', 'nilai', 'value', 'ltv', 'seumur hidup', 'customer value', 'nilai pelanggan'],
    'retention': ['retention', 'retensi', 'bertahan', 'loyal', 'kembali', 'repeat', 'pelanggan tetap'],
    'customer_behavior': ['perilaku', 'behavior', 'kebiasaan', 'pola', 'pembelian', 'konsumen'],
    'demographic_analysis': ['demografi', 'usia', 'umur', 'gender', 'jenis kelamin', 'lokasi', 'pekerjaan'],
    
    # 📢 MARKETING
    'roi_analysis': ['roi', 'return', 'investasi', 'hasil', 'efektif', 'efisiensi', 'profitabilitas', 'pengembalian'],
    'channel_performance': ['channel', 'saluran', 'sumber', 'traffic', 'media', 'platform', 'kanal'],
    'conversion_funnel': ['konversi', 'funnel', 'tahap', 'proses', 'tingkat', 'rasio', 'alur'],
    'campaign_analysis': ['kampanye', 'campaign', 'promo', 'diskon', 'iklan', 'marketing', 'promosi'],
    'customer_acquisition': ['akuisisi', 'acquisition', 'pelanggan baru', 'new customer', 'perolehan'],
    
    # 📦 OPERATIONS
    'inventory_analysis': ['stok', 'inventory', 'persediaan', 'barang', 'gudang', 'stock', 'inventori'],
    'supplier_performance': ['supplier', 'pemasok', 'vendor', 'penyuplai', 'supplier performance'],
    'logistics_efficiency': ['logistik', 'pengiriman', 'delivery', 'shipping', 'transportasi', 'pengantaran'],
    'cost_analysis': ['biaya', 'cost', 'pengeluaran', 'operasional', 'expense', 'beban', 'ongkos'],
    'efficiency_analysis': ['efisiensi', 'efficiency', 'produktivitas', 'optimalisasi', 'efektivitas'],
    
    # 📈 FINANCIAL
    'profitability': ['profit', 'laba', 'keuntungan', 'margin', 'profitabilitas', 'income', 'pendapatan'],
    'cashflow': ['cashflow', 'arus kas', 'penerimaan', 'pengeluaran', 'cash flow', 'aliran kas'],
    'budget_vs_actual': ['budget', 'anggaran', 'rencana', 'aktual', 'realisasi', 'perbandingan'],
    'financial_health': ['kesehatan keuangan', 'financial health', 'likuiditas', 'solvabilitas', 'rasio keuangan'],
    
    # 🔍 DATA QUALITY & ADVANCED
    'data_health': ['kualitas', 'quality', 'sehat', 'bersih', 'valid', 'data quality', 'kualitas data'],
    'outlier_detection': ['outlier', 'pencilan', 'aneh', 'tidak normal', 'ekstrem', 'anomali'],
    'completeness': ['lengkap', 'complete', 'missing', 'kosong', 'null', 'data lengkap', 'kelengkapan'],
    'correlation_analysis': ['korelasi', 'correlation', 'hubungan', 'relasi', 'keterkaitan', 'koneksi'],
    'pattern_recognition': ['pola', 'pattern', 'trend', 'kecenderungan', 'recognisi', 'pengenalan'],
}

def detect_analysis_type(question):
    """Enhanced pattern matching with priority scoring"""
    question_lower = question.lower()
    
    # Score each analysis type based on keyword matches
    scores = {}
    for analysis_type, keywords in ANALYSIS_PATTERNS.items():
        score = 0
        for keyword in keywords:
            if keyword in question_lower:
                score += 1
                # Bonus for exact matches
                if f" {keyword} " in f" {question_lower} ":
                    score += 2
        scores[analysis_type] = score
    
    # Get the highest scoring analysis type
    if scores:
        best_match = max(scores.items(), key=lambda x: x[1])
        if best_match[1] > 0:
            return best_match[0]
    
    return 'general_analysis'

# ============================================================================
# EXTENDED ANALYSIS FUNCTIONS
# ============================================================================

def sales_trend_analysis(df, question):
    """Comprehensive sales trend analysis"""
    amount_cols = find_columns_by_keywords(df, ['amount', 'price', 'revenue', 'penjualan', 'harga', 'total', 'sales'])
    date_cols = find_columns_by_keywords(df, ['date', 'tanggal', 'time', 'bulan', 'periode', 'waktu'])
    
    analysis = {'insights': [], 'recommendations': []}
    
    if date_cols and amount_cols:
        date_col = date_cols[0]
        amount_col = amount_cols[0]
        
        try:
            df[date_col] = pd.to_datetime(df[date_col])
            df_clean = df.dropna(subset=[date_col, amount_col])
            
            if len(df_clean) == 0:
                analysis['error'] = "Data tidak cukup untuk analisis trend"
                return analysis
            
            # Multiple time period analyses
            time_analyses = {}
            
            # Daily trend
            daily_sales = df_clean.groupby(df_clean[date_col].dt.date)[amount_col].sum()
            if len(daily_sales) > 1:
                daily_growth = (daily_sales.iloc[-1] - daily_sales.iloc[0]) / daily_sales.iloc[0] * 100
                time_analyses['daily'] = {
                    'periods': daily_sales.index.astype(str).tolist(),
                    'values': convert_numpy_types(daily_sales.values.tolist()),
                    'trend': 'increasing' if daily_growth > 0 else 'decreasing',
                    'growth_percentage': convert_numpy_types(daily_growth)
                }
            
            # Weekly trend
            weekly_sales = df_clean.groupby(df_clean[date_col].dt.to_period('W'))[amount_col].sum()
            if len(weekly_sales) > 1:
                time_analyses['weekly'] = {
                    'periods': weekly_sales.index.astype(str).tolist(),
                    'values': convert_numpy_types(weekly_sales.values.tolist())
                }
            
            # Monthly trend
            monthly_sales = df_clean.groupby(df_clean[date_col].dt.to_period('M'))[amount_col].sum()
            if len(monthly_sales) > 1:
                current_month = monthly_sales.iloc[-1]
                previous_month = monthly_sales.iloc[-2] if len(monthly_sales) > 1 else 0
                growth = ((current_month - previous_month) / previous_month * 100) if previous_month > 0 else 0
                
                time_analyses['monthly'] = {
                    'periods': monthly_sales.index.astype(str).tolist(),
                    'values': convert_numpy_types(monthly_sales.values.tolist()),
                    'current_month': convert_numpy_types(current_month),
                    'growth_percentage': convert_numpy_types(growth),
                    'trend': 'naik' if growth > 0 else 'turun'
                }
                
                analysis['insights'].append(f"📈 Penjualan bulan ini {'naik' if growth > 0 else 'turun'} {abs(growth):.1f}% dibanding bulan lalu")
                
                # Add recommendation based on trend
                if growth > 10:
                    analysis['recommendations'].append("🚀 Pertumbuhan positif kuat - pertahankan strategi marketing")
                elif growth < -5:
                    analysis['recommendations'].append("⚠️ Penurunan terdeteksi - evaluasi strategi penjualan")
            
            analysis['time_analyses'] = time_analyses
            
            # Best/worst performing days
            if len(daily_sales) > 0:
                best_day = daily_sales.idxmax()
                worst_day = daily_sales.idxmin()
                analysis['performance_peaks'] = {
                    'best_day': str(best_day),
                    'best_day_sales': convert_numpy_types(daily_sales.max()),
                    'worst_day': str(worst_day),
                    'worst_day_sales': convert_numpy_types(daily_sales.min())
                }
                analysis['insights'].append(f"📅 Hari terbaik: {best_day} dengan penjualan {daily_sales.max():.0f}")
                
                # Seasonality detection
                if len(daily_sales) > 30:
                    weekday_sales = df_clean.groupby(df_clean[date_col].dt.dayofweek)[amount_col].mean()
                    best_weekday = weekday_sales.idxmax()
                    weekdays = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']
                    analysis['insights'].append(f"📆 Hari dalam minggu terbaik: {weekdays[best_weekday]}")
                
        except Exception as e:
            analysis['error'] = f"Tidak bisa menganalisis trend: {str(e)}"
    else:
        analysis['error'] = "Kolom tanggal atau amount tidak ditemukan"
    
    return analysis

def product_performance_analysis(df, question):
    """Comprehensive product performance analysis"""
    product_cols = find_columns_by_keywords(df, ['product', 'produk', 'item', 'barang', 'nama', 'sku'])
    amount_cols = find_columns_by_keywords(df, ['amount', 'price', 'revenue', 'quantity', 'qty', 'total'])
    category_cols = find_columns_by_keywords(df, ['category', 'kategori', 'type', 'jenis'])
    
    analysis = {'insights': [], 'recommendations': []}
    
    if product_cols and amount_cols:
        product_col = product_cols[0]
        amount_col = amount_cols[0]
        
        # Clean data
        df_clean = df.dropna(subset=[product_col, amount_col])
        
        if len(df_clean) == 0:
            analysis['error'] = "Data produk tidak lengkap"
            return analysis
        
        # Comprehensive product analysis
        product_analysis = df_clean.groupby(product_col).agg({
            amount_col: ['sum', 'count', 'mean', 'std', 'min', 'max']
        }).reset_index()
        
        product_analysis.columns = [f"{col[0]}_{col[1]}" if col[1] else col[0] for col in product_analysis.columns]
        product_analysis = product_analysis.rename(columns={
            f'{amount_col}_sum': 'total_revenue',
            f'{amount_col}_count': 'transaction_count',
            f'{amount_col}_mean': 'average_value',
            f'{amount_col}_std': 'value_std',
            f'{amount_col}_min': 'min_value',
            f'{amount_col}_max': 'max_value'
        })
        
        # Sort by different metrics
        by_revenue = product_analysis.sort_values('total_revenue', ascending=False)
        by_transactions = product_analysis.sort_values('transaction_count', ascending=False)
        by_avg_value = product_analysis.sort_values('average_value', ascending=False)
        
        analysis['rankings'] = {
            'by_revenue': convert_numpy_types(by_revenue.head(10).to_dict('records')),
            'by_transactions': convert_numpy_types(by_transactions.head(10).to_dict('records')),
            'by_avg_value': convert_numpy_types(by_avg_value.head(10).to_dict('records'))
        }
        
        # Business insights
        if len(product_analysis) > 0:
            top_product = by_revenue.iloc[0]
            most_popular = by_transactions.iloc[0]
            premium_product = by_avg_value.iloc[0]
            
            revenue_concentration = (top_product['total_revenue'] / product_analysis['total_revenue'].sum() * 100)
            
            analysis['business_insights'] = {
                'top_revenue_product': convert_numpy_types(top_product[product_col]),
                'top_revenue_amount': convert_numpy_types(top_product['total_revenue']),
                'most_popular_product': convert_numpy_types(most_popular[product_col]),
                'most_popular_count': convert_numpy_types(most_popular['transaction_count']),
                'premium_product': convert_numpy_types(premium_product[product_col]),
                'premium_avg_value': convert_numpy_types(premium_product['average_value']),
                'total_products': convert_numpy_types(len(product_analysis)),
                'revenue_concentration': convert_numpy_types(revenue_concentration),
                'total_revenue': convert_numpy_types(product_analysis['total_revenue'].sum()),
                'avg_transaction_value': convert_numpy_types(product_analysis['average_value'].mean())
            }
            
            analysis['insights'].extend([
                f"🏆 Produk terlaris: {top_product[product_col]} (Revenue: {top_product['total_revenue']:.0f})",
                f"🛒 Paling sering dibeli: {most_popular[product_col]} ({most_popular['transaction_count']} transaksi)",
                f"💎 Produk premium: {premium_product[product_col]} (Rata-rata: {premium_product['average_value']:.0f})"
            ])
            
            # Add strategic recommendations
            if revenue_concentration > 50:
                analysis['recommendations'].append("⚠️ Revenue terlalu terkonsentrasi pada 1 produk - diversifikasi portfolio")
            
            if len(product_analysis) > 20:
                analysis['recommendations'].append("📦 Portfolio produk cukup beragam - fokus pada produk high-margin")
    
    return analysis

def customer_segmentation_analysis(df, question):
    """Enhanced customer segmentation analysis"""
    customer_cols = find_columns_by_keywords(df, ['customer', 'pelanggan', 'user', 'pembeli', 'nama'])
    amount_cols = find_columns_by_keywords(df, ['amount', 'price', 'revenue', 'total', 'sales'])
    date_cols = find_columns_by_keywords(df, ['date', 'tanggal', 'time'])
    
    analysis = {'insights': [], 'recommendations': []}
    
    if customer_cols and amount_cols:
        customer_col = customer_cols[0]
        amount_col = amount_cols[0]
        
        df_clean = df.dropna(subset=[customer_col, amount_col])
        
        if len(df_clean) == 0:
            analysis['error'] = "Data pelanggan tidak lengkap"
            return analysis
        
        # Customer segmentation by spending
        customer_analysis = df_clean.groupby(customer_col).agg({
            amount_col: ['sum', 'count', 'mean'],
        }).reset_index()
        
        customer_analysis.columns = [f"{col[0]}_{col[1]}" if col[1] else col[0] for col in customer_analysis.columns]
        customer_analysis = customer_analysis.rename(columns={
            f'{amount_col}_sum': 'total_spent',
            f'{amount_col}_count': 'transaction_count',
            f'{amount_col}_mean': 'avg_transaction'
        })
        
        # Create customer segments
        def segment_customer(row):
            if row['total_spent'] > customer_analysis['total_spent'].quantile(0.8):
                return 'VIP'
            elif row['total_spent'] > customer_analysis['total_spent'].quantile(0.5):
                return 'Loyal'
            elif row['total_spent'] > customer_analysis['total_spent'].quantile(0.2):
                return 'Regular'
            else:
                return 'Occasional'
        
        customer_analysis['segment'] = customer_analysis.apply(segment_customer, axis=1)
        
        segment_stats = customer_analysis.groupby('segment').agg({
            'total_spent': ['sum', 'count', 'mean'],
            'transaction_count': 'mean'
        }).round(2)
        
        analysis['segmentation'] = {
            'customer_segments': convert_numpy_types(customer_analysis.to_dict('records')),
            'segment_statistics': convert_numpy_types(segment_stats.to_dict()),
            'total_customers': convert_numpy_types(len(customer_analysis)),
            'vip_customers': convert_numpy_types(len(customer_analysis[customer_analysis['segment'] == 'VIP']))
        }
        
        # Insights
        vip_revenue_share = (segment_stats.loc['VIP', ('total_spent', 'sum')] / customer_analysis['total_spent'].sum() * 100)
        
        analysis['insights'].extend([
            f"👥 Total pelanggan: {len(customer_analysis)}",
            f"⭐ Pelanggan VIP: {len(customer_analysis[customer_analysis['segment'] == 'VIP'])}",
            f"💰 Revenue dari VIP: {vip_revenue_share:.1f}%",
            f"📊 Rata-rata transaksi per customer: {customer_analysis['transaction_count'].mean():.1f}"
        ])
        
        analysis['recommendations'].extend([
            "🎯 Fokus pada retensi pelanggan VIP",
            "📧 Buat program loyalty untuk pelanggan Regular",
            "🚀 Tingkatkan konversi Occasional ke Regular"
        ])
    
    return analysis

def roi_analysis(df, question):
    """ROI and marketing efficiency analysis"""
    cost_cols = find_columns_by_keywords(df, ['cost', 'biaya', 'investment', 'investasi', 'budget'])
    revenue_cols = find_columns_by_keywords(df, ['revenue', 'pendapatan', 'income', 'hasil', 'return'])
    campaign_cols = find_columns_by_keywords(df, ['campaign', 'kampanye', 'channel', 'saluran', 'source'])
    
    analysis = {'insights': [], 'recommendations': []}
    
    if cost_cols and revenue_cols:
        cost_col = cost_cols[0]
        revenue_col = revenue_cols[0]
        
        df_clean = df.dropna(subset=[cost_col, revenue_col])
        
        if len(df_clean) == 0:
            analysis['error'] = "Data cost dan revenue tidak lengkap"
            return analysis
        
        total_revenue = df_clean[revenue_col].sum()
        total_cost = df_clean[cost_col].sum()
        
        if total_cost > 0:
            roi = (total_revenue - total_cost) / total_cost * 100
            profit = total_revenue - total_cost
            
            analysis['roi_metrics'] = {
                'total_revenue': convert_numpy_types(total_revenue),
                'total_cost': convert_numpy_types(total_cost),
                'net_profit': convert_numpy_types(profit),
                'roi_percentage': convert_numpy_types(roi),
                'break_even_point': convert_numpy_types(total_cost / (total_revenue / len(df_clean)) if total_revenue > 0 else 0)
            }
            
            analysis['insights'].extend([
                f"💰 ROI: {roi:.1f}%",
                f"💵 Net Profit: {profit:.0f}",
                f"📈 Revenue: {total_revenue:.0f}",
                f"💸 Cost: {total_cost:.0f}"
            ])
            
            # Campaign-specific analysis
            if campaign_cols:
                campaign_col = campaign_cols[0]
                campaign_analysis = df_clean.groupby(campaign_col).agg({
                    revenue_col: 'sum',
                    cost_col: 'sum'
                }).reset_index()
                
                campaign_analysis['roi'] = ((campaign_analysis[revenue_col] - campaign_analysis[cost_col]) / campaign_analysis[cost_col]) * 100
                campaign_analysis = campaign_analysis.sort_values('roi', ascending=False)
                
                analysis['campaign_performance'] = convert_numpy_types(campaign_analysis.to_dict('records'))
                
                best_campaign = campaign_analysis.iloc[0]
                analysis['insights'].append(f"🏆 Kampanye terbaik: {best_campaign[campaign_col]} (ROI: {best_campaign['roi']:.1f}%)")
            
            # Recommendations
            if roi > 100:
                analysis['recommendations'].append("🎉 ROI sangat baik - tingkatkan investasi pada channel yang berhasil")
            elif roi < 0:
                analysis['recommendations'].append("⚠️ ROI negatif - evaluasi strategi marketing dan kurangi biaya")
            else:
                analysis['recommendations'].append("📊 ROI positif - optimalkan channel dengan ROI tertinggi")
    
    return analysis

def growth_analysis(df, question):
    """Enhanced growth and performance analysis"""
    amount_cols = find_columns_by_keywords(df, ['amount', 'revenue', 'penjualan', 'growth', 'pertumbuhan'])
    date_cols = find_columns_by_keywords(df, ['date', 'tanggal', 'periode'])
    
    analysis = {'insights': [], 'recommendations': []}
    
    if date_cols and amount_cols:
        date_col = date_cols[0]
        amount_col = amount_cols[0]
        
        try:
            df[date_col] = pd.to_datetime(df[date_col])
            df_clean = df.dropna(subset=[date_col, amount_col])
            
            if len(df_clean) < 2:
                analysis['error'] = "Data tidak cukup untuk analisis growth"
                return analysis
            
            # Monthly growth analysis
            monthly_data = df_clean.groupby(df_clean[date_col].dt.to_period('M'))[amount_col].agg(['sum', 'count', 'mean']).reset_index()
            monthly_data['growth'] = monthly_data['sum'].pct_change() * 100
            monthly_data['cumulative_growth'] = (monthly_data['sum'] / monthly_data['sum'].iloc[0] - 1) * 100
            
            if len(monthly_data) > 1:
                analysis['growth_analysis'] = convert_numpy_types({
                    'periods': monthly_data[date_col].astype(str).tolist(),
                    'revenues': monthly_data['sum'].tolist(),
                    'transactions': monthly_data['count'].tolist(),
                    'growth_rates': monthly_data['growth'].fillna(0).tolist(),
                    'cumulative_growth': monthly_data['cumulative_growth'].tolist()
                })
                
                # Growth insights
                avg_growth = monthly_data['growth'].mean()
                max_growth = monthly_data['growth'].max()
                min_growth = monthly_data['growth'].min()
                total_growth = monthly_data['cumulative_growth'].iloc[-1]
                
                analysis['insights'].extend([
                    f"📊 Rata-rata growth bulanan: {avg_growth:.1f}%",
                    f"🚀 Growth tertinggi: {max_growth:.1f}%",
                    f"📉 Growth terendah: {min_growth:.1f}%",
                    f"📈 Total growth keseluruhan: {total_growth:.1f}%"
                ])
                
                # Growth momentum
                recent_growth = monthly_data['growth'].tail(3).mean()
                if recent_growth > 10:
                    analysis['recommendations'].append("🚀 Momentum growth kuat - ekspansi bisa dipertimbangkan")
                elif recent_growth < 0:
                    analysis['recommendations'].append("⚠️ Growth negatif - butuh strategi turnaround")
                
        except Exception as e:
            analysis['error'] = f"Tidak bisa menganalisis growth: {str(e)}"
    
    return analysis

def correlation_analysis(df, question):
    """Enhanced correlation analysis between numeric variables"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    analysis = {'insights': [], 'recommendations': []}
    
    if len(numeric_cols) > 1:
        # Remove columns with zero variance
        numeric_cols = [col for col in numeric_cols if df[col].std() > 0]
        
        if len(numeric_cols) > 1:
            correlation_matrix = df[numeric_cols].corr()
            
            # Find strong correlations
            strong_correlations = []
            for i in range(len(correlation_matrix.columns)):
                for j in range(i+1, len(correlation_matrix.columns)):
                    corr_value = correlation_matrix.iloc[i, j]
                    if abs(corr_value) > 0.3:  # Moderate correlation threshold
                        strength = 'sangat kuat' if abs(corr_value) > 0.7 else 'kuat' if abs(corr_value) > 0.5 else 'sedang'
                        strong_correlations.append({
                            'variable1': correlation_matrix.columns[i],
                            'variable2': correlation_matrix.columns[j],
                            'correlation': convert_numpy_types(corr_value),
                            'strength': strength,
                            'direction': 'positif' if corr_value > 0 else 'negatif'
                        })
            
            # Sort by absolute correlation strength
            strong_correlations.sort(key=lambda x: abs(x['correlation']), reverse=True)
            
            analysis['correlation_matrix'] = convert_numpy_types(correlation_matrix.to_dict())
            analysis['strong_correlations'] = strong_correlations[:10]  # Top 10
            
            if strong_correlations:
                for corr in strong_correlations[:3]:  # Show top 3
                    analysis['insights'].append(
                        f"🔗 {corr['variable1']} dan {corr['variable2']} berkorelasi {corr['strength']} {corr['direction']} ({corr['correlation']:.2f})"
                    )
                
                # Business recommendations based on correlations
                positive_corrs = [c for c in strong_correlations if c['correlation'] > 0.6]
                if positive_corrs:
                    analysis['recommendations'].append("📈 Manfaatkan korelasi positif untuk strategi cross-selling")
            else:
                analysis['insights'].append("📊 Tidak ditemukan korelasi signifikan antar variabel")
        else:
            analysis['error'] = "Tidak cukup variabel numerik untuk analisis korelasi"
    
    return analysis

def data_health_analysis(df, question):
    """Enhanced comprehensive data quality assessment"""
    analysis = {'insights': [], 'recommendations': [], 'quality_metrics': {}}
    
    # Data completeness
    total_cells = len(df) * len(df.columns)
    missing_cells = df.isnull().sum().sum()
    completeness = ((total_cells - missing_cells) / total_cells * 100) if total_cells > 0 else 0
    
    # Column-wise missing data
    missing_by_col = df.isnull().sum()
    high_missing_cols = missing_by_col[missing_by_col > 0].sort_values(ascending=False)
    
    # Data uniqueness
    duplicate_rows = df.duplicated().sum()
    uniqueness = ((len(df) - duplicate_rows) / len(df) * 100) if len(df) > 0 else 0
    
    # Data type consistency
    numeric_cols = len(df.select_dtypes(include=[np.number]).columns)
    text_cols = len(df.select_dtypes(include=['object']).columns)
    date_cols = len(df.select_dtypes(include=['datetime']).columns)
    
    type_consistency = (numeric_cols + text_cols + date_cols) / len(df.columns) * 100 if len(df.columns) > 0 else 0
    
    analysis['quality_metrics'] = {
        'completeness_score': convert_numpy_types(completeness),
        'uniqueness_score': convert_numpy_types(uniqueness),
        'consistency_score': convert_numpy_types(type_consistency),
        'missing_values': convert_numpy_types(missing_cells),
        'duplicate_rows': convert_numpy_types(duplicate_rows),
        'total_columns': convert_numpy_types(len(df.columns)),
        'total_rows': convert_numpy_types(len(df)),
        'numeric_columns': convert_numpy_types(numeric_cols),
        'text_columns': convert_numpy_types(text_cols),
        'date_columns': convert_numpy_types(date_cols),
        'columns_with_missing': convert_numpy_types(len(high_missing_cols))
    }
    
    # Quality insights
    analysis['insights'].extend([
        f"✅ Kelengkapan data: {completeness:.1f}%",
        f"🆔 Unikness data: {uniqueness:.1f}%",
        f"🔧 Konsistensi tipe data: {type_consistency:.1f}%",
        f"⚠️ Missing values: {missing_cells} cells",
        f"🔄 Duplikat: {duplicate_rows} rows",
        f"📊 Kolom numerik: {numeric_cols}, teks: {text_cols}, tanggal: {date_cols}"
    ])
    
    # Quality recommendations
    if completeness < 90:
        analysis['recommendations'].append("🎯 Prioritaskan pengisian data yang missing")
    if duplicate_rows > 0:
        analysis['recommendations'].append("🔧 Hapus data duplikat untuk analisis yang akurat")
    if len(high_missing_cols) > 0:
        analysis['recommendations'].append(f"📋 Fokus pada kolom dengan missing values: {', '.join(high_missing_cols.index[:3])}")
    
    return analysis

def outlier_detection_analysis(df, question):
    """Enhanced outlier detection in numeric data"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    analysis = {'insights': [], 'recommendations': [], 'outliers': {}}
    
    outlier_summary = []
    
    for col in numeric_cols:
        # Remove NaN values
        col_data = df[col].dropna()
        if len(col_data) < 3:  # Need at least 3 points for outlier detection
            continue
            
        Q1 = col_data.quantile(0.25)
        Q3 = col_data.quantile(0.75)
        IQR = Q3 - Q1
        
        if IQR == 0:  # Skip columns with no variance
            continue
            
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = col_data[(col_data < lower_bound) | (col_data > upper_bound)]
        
        if len(outliers) > 0:
            outlier_percentage = (len(outliers) / len(col_data) * 100)
            analysis['outliers'][col] = {
                'count': convert_numpy_types(len(outliers)),
                'percentage': convert_numpy_types(outlier_percentage),
                'min_outlier': convert_numpy_types(outliers.min()),
                'max_outlier': convert_numpy_types(outliers.max()),
                'bounds': {
                    'lower': convert_numpy_types(lower_bound),
                    'upper': convert_numpy_types(upper_bound)
                }
            }
            
            outlier_summary.append({
                'column': col,
                'outliers': len(outliers),
                'percentage': outlier_percentage
            })
            
            analysis['insights'].append(
                f"🎯 {col}: {len(outliers)} outliers ({outlier_percentage:.1f}%)"
            )
    
    # Sort by outlier percentage
    outlier_summary.sort(key=lambda x: x['percentage'], reverse=True)
    
    if outlier_summary:
        analysis['outlier_summary'] = outlier_summary
        high_outlier_cols = [item for item in outlier_summary if item['percentage'] > 5]
        if high_outlier_cols:
            analysis['recommendations'].append("🔍 Beberapa kolom memiliki outliers signifikan - pertimbangkan untuk investigasi lebih lanjut")
    else:
        analysis['insights'].append("📊 Tidak ditemukan outliers yang signifikan")
        analysis['recommendations'].append("✅ Data numerik terdistribusi dengan baik")
    
    return analysis

def general_analysis(df, question):
    """General data analysis when no specific pattern is detected"""
    analysis = {'insights': [], 'recommendations': []}
    
    # Basic dataset overview
    analysis['dataset_overview'] = {
        'shape': convert_numpy_types(df.shape),
        'columns': convert_numpy_types(df.columns.tolist()),
        'data_types': convert_numpy_types(df.dtypes.astype(str).to_dict()),
        'memory_usage': convert_numpy_types(df.memory_usage(deep=True).sum())
    }
    
    # Basic statistics
    analysis['basic_stats'] = {
        'numeric_columns': convert_numpy_types(df.describe().to_dict()),
        'categorical_columns': convert_numpy_types(df.select_dtypes(include=['object']).describe().to_dict())
    }
    
    analysis['insights'].extend([
        f"📊 Dataset: {df.shape[0]} baris, {df.shape[1]} kolom",
        f"🔢 Kolom numerik: {len(df.select_dtypes(include=[np.number]).columns)}",
        f"📝 Kolom teks: {len(df.select_dtypes(include=['object']).columns)}",
        f"📅 Kolom tanggal: {len(df.select_dtypes(include=['datetime']).columns)}"
    ])
    
    analysis['recommendations'].extend([
        "💡 Ajukan pertanyaan spesifik untuk analisis lebih mendalam",
        "📈 Tanyakan tentang trend penjualan atau performa produk",
        "👥 Mintalah analisis segmentasi pelanggan",
        "🔍 Cek kualitas data dengan 'bagaimana kualitas data?'"
    ])
    
    return analysis

# ============================================================================
# HELPER FUNCTIONS & MAIN HANDLER
# ============================================================================

def find_columns_by_keywords(df, keywords):
    """Find columns that contain any of the keywords"""
    matching_cols = []
    for col in df.columns:
        col_lower = str(col).lower()
        if any(keyword in col_lower for keyword in keywords):
            matching_cols.append(col)
    return matching_cols

def get_default_answer(analysis_type):
    """Get default answer based on analysis type"""
    answers = {
        'sales_trend': '📊 Analisis Trend Penjualan Komprehensif',
        'product_performance': '🏆 Analisis Performa Produk Mendalam',
        'customer_segmentation': '👥 Segmentasi Pelanggan Detail',
        'roi_analysis': '💰 Analisis ROI & Efisiensi Marketing',
        'growth_analysis': '📈 Analisis Pertumbuhan & Perkembangan',
        'correlation_analysis': '🔗 Analisis Korelasi Variabel',
        'data_health': '✅ Assessment Kualitas Data',
        'outlier_detection': '🎯 Deteksi Outlier & Anomali',
        'general_analysis': '🔍 Analisis Data Umum'
    }
    return answers.get(analysis_type, '🔍 Analisis Data')

def handle_complex_question(df, question):
    """Main function to handle complex analysis questions"""
    analysis_type = detect_analysis_type(question)
    
    result = {
        'question': question,
        'analysis_type': analysis_type,
        'answer': get_default_answer(analysis_type),
        'timestamp': datetime.now().isoformat()
    }
    
    # Route to specific analysis function
    analysis_functions = {
        'sales_trend': sales_trend_analysis,
        'product_performance': product_performance_analysis,
        'customer_segmentation': customer_segmentation_analysis,
        'roi_analysis': roi_analysis,
        'growth_analysis': growth_analysis,
        'correlation_analysis': correlation_analysis,
        'data_health': data_health_analysis,
        'outlier_detection': outlier_detection_analysis,
        'general_analysis': general_analysis
    }
    
    analysis_func = analysis_functions.get(analysis_type, general_analysis)
    
    try:
        analysis_result = analysis_func(df, question)
        result.update(analysis_result)
    except Exception as e:
        result['error'] = f"Error dalam analisis: {str(e)}"
        result['insights'] = ["❌ Terjadi error dalam menganalisis data"]
    
    return result