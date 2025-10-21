import pandas as pd
import numpy as np
from datetime import datetime
import json

def generate_analysis_report():
    """Generate a comprehensive analysis report from the Netflix dataset"""
    
    # Load data
    df = pd.read_csv('Netflix Dataset.csv')
    
    # Data preprocessing
    df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')
    df['Year'] = df['Release_Date'].dt.year
    df['Month'] = df['Release_Date'].dt.month
    
    # Clean duration column
    df['Duration_Minutes'] = df['Duration'].str.extract(r'(\d+)').astype(float)
    df['Duration_Seasons'] = df['Duration'].str.extract(r'(\d+)\s*Season').astype(float)
    
    # Clean country data
    df['Country'] = df['Country'].fillna('Unknown')
    df['Country'] = df['Country'].str.split(',').str[0].str.strip()
    
    # Generate report
    report = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'dataset_summary': {
            'total_records': len(df),
            'total_columns': len(df.columns),
            'date_range': {
                'earliest': df['Release_Date'].min().strftime('%Y-%m-%d') if pd.notna(df['Release_Date'].min()) else 'Unknown',
                'latest': df['Release_Date'].max().strftime('%Y-%m-%d') if pd.notna(df['Release_Date'].max()) else 'Unknown'
            }
        },
        'content_distribution': {
            'movies': len(df[df['Category'] == 'Movie']),
            'tv_shows': len(df[df['Category'] == 'TV Show']),
            'movies_percentage': round(len(df[df['Category'] == 'Movie']) / len(df) * 100, 2),
            'tv_shows_percentage': round(len(df[df['Category'] == 'TV Show']) / len(df) * 100, 2)
        },
        'top_countries': df['Country'].value_counts().head(10).to_dict(),
        'rating_distribution': df['Rating'].value_counts().to_dict(),
        'yearly_trends': df.groupby('Year').size().to_dict(),
        'monthly_trends': df.groupby('Month').size().to_dict(),
        'duration_analysis': {
            'movies': {
                'avg_duration': round(df[df['Category'] == 'Movie']['Duration_Minutes'].mean(), 2),
                'min_duration': df[df['Category'] == 'Movie']['Duration_Minutes'].min(),
                'max_duration': df[df['Category'] == 'Movie']['Duration_Minutes'].max()
            },
            'tv_shows': {
                'avg_seasons': round(df[df['Category'] == 'TV Show']['Duration_Seasons'].mean(), 2),
                'min_seasons': df[df['Category'] == 'TV Show']['Duration_Seasons'].min(),
                'max_seasons': df[df['Category'] == 'TV Show']['Duration_Seasons'].max()
            }
        }
    }
    
    # Generate insights
    insights = []
    
    # Content distribution insights
    if report['content_distribution']['movies_percentage'] > 60:
        insights.append("Movies dominate the catalog with over 60% of content, indicating Netflix's focus on cinematic content.")
    else:
        insights.append("Balanced content distribution between movies and TV shows suggests diverse viewing preferences.")
    
    # Country insights
    top_country = list(report['top_countries'].keys())[0]
    top_country_percentage = round(report['top_countries'][top_country] / report['dataset_summary']['total_records'] * 100, 2)
    insights.append(f"{top_country} leads content production with {top_country_percentage}% of total content.")
    
    # Rating insights
    top_rating = list(report['rating_distribution'].keys())[0]
    top_rating_percentage = round(report['rating_distribution'][top_rating] / report['dataset_summary']['total_records'] * 100, 2)
    insights.append(f"{top_rating} content dominates with {top_rating_percentage}% of the catalog, targeting mature audiences.")
    
    # Peak year insights
    peak_year = max(report['yearly_trends'], key=report['yearly_trends'].get)
    insights.append(f"Content releases peaked in {peak_year} with {report['yearly_trends'][peak_year]} titles.")
    
    report['insights'] = insights
    
    # Strategic recommendations
    recommendations = [
        "Focus on underrepresented genres to capture niche audiences and increase content diversity.",
        "Increase international content production to expand global market reach and cultural representation.",
        "Invest in original content production to reduce dependency on licensed content and improve profit margins.",
        "Optimize release schedules based on historical performance data to maximize audience engagement.",
        "Develop content for different rating categories to cater to diverse age groups and viewing preferences."
    ]
    
    report['recommendations'] = recommendations
    
    return report

def save_report_to_file(report, filename='netflix_analysis_report.json'):
    """Save the analysis report to a JSON file"""
    with open(filename, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"📊 Analysis report saved to {filename}")

def print_report_summary(report):
    """Print a summary of the analysis report"""
    print("🎬 Netflix Content Analysis Report")
    print("=" * 50)
    print(f"📅 Analysis Date: {report['analysis_date']}")
    print(f"📊 Total Records: {report['dataset_summary']['total_records']:,}")
    print(f"📈 Date Range: {report['dataset_summary']['date_range']['earliest']} to {report['dataset_summary']['date_range']['latest']}")
    print()
    
    print("🎭 Content Distribution:")
    print(f"   Movies: {report['content_distribution']['movies']:,} ({report['content_distribution']['movies_percentage']}%)")
    print(f"   TV Shows: {report['content_distribution']['tv_shows']:,} ({report['content_distribution']['tv_shows_percentage']}%)")
    print()
    
    print("🌍 Top 5 Countries:")
    for i, (country, count) in enumerate(list(report['top_countries'].items())[:5], 1):
        percentage = round(count / report['dataset_summary']['total_records'] * 100, 2)
        print(f"   {i}. {country}: {count:,} ({percentage}%)")
    print()
    
    print("📊 Top 5 Ratings:")
    for i, (rating, count) in enumerate(list(report['rating_distribution'].items())[:5], 1):
        percentage = round(count / report['dataset_summary']['total_records'] * 100, 2)
        print(f"   {i}. {rating}: {count:,} ({percentage}%)")
    print()
    
    print("💡 Key Insights:")
    for i, insight in enumerate(report['insights'], 1):
        print(f"   {i}. {insight}")
    print()
    
    print("🎯 Strategic Recommendations:")
    for i, rec in enumerate(report['recommendations'], 1):
        print(f"   {i}. {rec}")

if __name__ == "__main__":
    try:
        report = generate_analysis_report()
        print_report_summary(report)
        save_report_to_file(report)
        print("\n✅ Analysis complete!")
    except Exception as e:
        print(f"❌ Error generating report: {e}")
