import json
import glob
import statistics
from datetime import datetime

def analyze_survey_data():
    """Analyze survey questionnaire data"""
    print("📋 User Survey Data Analysis")
    print("=" * 60)
    
    # Find all survey files
    survey_files = glob.glob("survey_*.json")
    
    if not survey_files:
        print("❌ No survey data files found")
        print("Please place collected survey_*.json files in current folder")
        return
    
    print(f"Found {len(survey_files)} survey questionnaires")
    
    all_data = []
    json_scores = []
    xml_scores = []
    preferences = []
    
    # Read all data
    for file in survey_files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                all_data.append(data)
                
                # Collect scores
                if data.get('json_ease'):
                    json_scores.append(int(data['json_ease']))
                if data.get('xml_ease'):
                    xml_scores.append(int(data['xml_ease']))
                if data.get('preference'):
                    preferences.append(data['preference'])
                    
        except Exception as e:
            print(f"  Error reading file {file}: {e}")
    
    if not all_data:
        print("❌ No valid data")
        return
    
    print(f"\n📊 Participants: {len(all_data)}")
    
    # Analyze JSON scores
    if json_scores:
        print(f"\n✅ JSON Ease of Use Score (1-5):")
        print(f"   Average: {statistics.mean(json_scores):.2f}")
        print(f"   Highest: {max(json_scores)}")
        print(f"   Lowest: {min(json_scores)}")
        
        # Score distribution
        for i in range(1, 6):
            count = json_scores.count(i)
            percentage = (count / len(json_scores)) * 100
            print(f"   {i} points: {count} people ({percentage:.1f}%)")
    
    # Analyze XML scores
    if xml_scores:
        print(f"\n✅ XML Ease of Use Score (1-5):")
        print(f"   Average: {statistics.mean(xml_scores):.2f}")
        print(f"   Highest: {max(xml_scores)}")
        print(f"   Lowest: {min(xml_scores)}")
        
        for i in range(1, 6):
            count = xml_scores.count(i)
            percentage = (count / len(xml_scores)) * 100
            print(f"   {i} points: {count} people ({percentage:.1f}%)")
    
    # Analyze preference choices
    if preferences:
        print(f"\n❤️ Format Preference:")
        json_pref = preferences.count('json')
        xml_pref = preferences.count('xml')
        depends_pref = preferences.count('depends')
        
        total = len(preferences)
        print(f"   Prefer JSON: {json_pref} people ({json_pref/total*100:.1f}%)")
        print(f"   Prefer XML:  {xml_pref} people ({xml_pref/total*100:.1f}%)")
        print(f"   Depends:     {depends_pref} people ({depends_pref/total*100:.1f}%)")
    
    # Collect common comments
    print(f"\n💬 User Feedback Summary:")
    
    json_weaknesses = []
    xml_weaknesses = []
    reasons = []
    
    for data in all_data:
        if data.get('json_weakness'):
            json_weaknesses.append(data['json_weakness'])
        if data.get('xml_weakness'):
            xml_weaknesses.append(data['xml_weakness'])
        if data.get('reason'):
            reasons.append(data['reason'])
    
    if json_weaknesses:
        print(f"\n📝 Main disadvantages of JSON:")
        for i, weakness in enumerate(json_weaknesses[:5], 1):
            if weakness.strip():
                print(f"   {i}. {weakness[:100]}...")
    
    if xml_weaknesses:
        print(f"\n📝 Main disadvantages of XML:")
        for i, weakness in enumerate(xml_weaknesses[:5], 1):
            if weakness.strip():
                print(f"   {i}. {weakness[:100]}...")
    
    if reasons:
        print(f"\n📝 Reasons for preference:")
        for i, reason in enumerate(reasons[:5], 1):
            if reason.strip():
                print(f"   {i}. {reason[:100]}...")
    
    # Generate summary report
    print(f"\n" + "=" * 60)
    print("📈 Survey Conclusions Summary:")
    
    if json_scores and xml_scores:
        json_avg = statistics.mean(json_scores)
        xml_avg = statistics.mean(xml_scores)
        
        if json_avg > xml_avg:
            diff = json_avg - xml_avg
            print(f"  1. JSON has higher ease of use score ({json_avg:.2f} vs {xml_avg:.2f})")
        else:
            diff = xml_avg - json_avg
            print(f"  1. XML has higher ease of use score ({xml_avg:.2f} vs {json_avg:.2f})")
    
    if preferences:
        if preferences.count('json') > preferences.count('xml'):
            print(f"  2. Majority of developers prefer using JSON")
        else:
            print(f"  2. Majority of developers prefer using XML")
    
    print(f"  3. Survey sample size: {len(all_data)} developers")
    print(f"  4. Data collection time: {datetime.now().strftime('%Y-%m-%d')}")
    
    # Save analysis results
    results = {
        'total_participants': len(all_data),
        'json_avg_score': statistics.mean(json_scores) if json_scores else 0,
        'xml_avg_score': statistics.mean(xml_scores) if xml_scores else 0,
        'preferences': {
            'json': preferences.count('json'),
            'xml': preferences.count('xml'),
            'depends': preferences.count('depends')
        },
        'json_weaknesses': json_weaknesses[:10],
        'xml_weaknesses': xml_weaknesses[:10],
        'analysis_date': datetime.now().isoformat()
    }
    
    with open('survey_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Analysis results saved to: survey_analysis.json")

def main():
    print("User Survey Data Analysis Tool")
    print("Ensure collected survey_*.json files are in current folder")
    print("Press Enter to start analysis...")
    
    try:
        input()
        analyze_survey_data()
    except Exception as e:
        print(f"Error during analysis: {e}")

if __name__ == "__main__":
    main()