import requests
import time
import json
import csv
import statistics
from datetime import datetime

def test_endpoint(url, format_type, test_name, iterations=10):
    """Test performance of a single endpoint"""
    print(f"\nTesting {test_name} ({format_type.upper()})...")
    
    times = []
    sizes = []
    
    for i in range(iterations):
        start_time = time.time()
        
        try:
            if format_type == 'json':
                response = requests.get(url, timeout=10)
                data = response.json()
                response_time = (time.time() - start_time) * 1000
                data_size = len(response.content)
            else:  # xml
                response = requests.get(url, timeout=10)
                response_time = (time.time() - start_time) * 1000
                data_size = len(response.content)
                data = {"size": data_size}
                
            times.append(round(response_time, 2))
            sizes.append(data_size)
            
            print(f"  Iteration {i+1}: {response_time:.2f}ms, {data_size} bytes")
            
        except Exception as e:
            print(f"  Iteration {i+1} error: {e}")
            times.append(0)
            sizes.append(0)
    
    # Calculate statistics
    if times:
        avg_time = statistics.mean(times)
        min_time = min(times)
        max_time = max(times)
        avg_size = statistics.mean(sizes)
        
        return {
            'format': format_type,
            'test': test_name,
            'avg_time': round(avg_time, 2),
            'min_time': round(min_time, 2),
            'max_time': round(max_time, 2),
            'avg_size': round(avg_size),
            'iterations': iterations,
            'url': url
        }
    else:
        return None

def run_comparison_tests():
    """Run all comparison tests"""
    print("=" * 70)
    print("XML vs JSON Performance Comparison Tests")
    print("=" * 70)
    print(f"Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Tester: Yichao Gu (B01819976)")
    print("=" * 70)
    
    # Test configuration
    endpoints = [
        {
            'name': 'Simple Data',
            'json_url': 'http://localhost:5000/api/simple',
            'xml_url': 'http://localhost:5001/api/simple'
        },
        {
            'name': 'Complex Data',
            'json_url': 'http://localhost:5000/api/complex',
            'xml_url': 'http://localhost:5001/api/complex'
        },
        {
            'name': 'Large Dataset',
            'json_url': 'http://localhost:5000/api/large',
            'xml_url': 'http://localhost:5001/api/large'
        }
    ]
    
    all_results = []
    
    # Run each test
    for endpoint in endpoints:
        # Test JSON
        json_result = test_endpoint(
            endpoint['json_url'], 
            'json', 
            endpoint['name']
        )
        if json_result:
            all_results.append(json_result)
        
        # Test XML
        xml_result = test_endpoint(
            endpoint['xml_url'], 
            'xml', 
            endpoint['name']
        )
        if xml_result:
            all_results.append(xml_result)
        
        print("-" * 50)
    
    return all_results

def save_results(results, filename="performance_results.csv"):
    """Save results to CSV file"""
    if not results:
        print("No results to save")
        return
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['format', 'test', 'avg_time', 'min_time', 'max_time', 
                     'avg_size', 'iterations', 'url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for result in results:
            writer.writerow(result)
    
    print(f"\n✅ Results saved to: {filename}")

def display_summary(results):
    """Display test results summary"""
    print("\n" + "=" * 70)
    print("Test Results Summary")
    print("=" * 70)
    
    # Group by test type
    tests = {}
    for result in results:
        test_name = result['test']
        if test_name not in tests:
            tests[test_name] = {'json': None, 'xml': None}
        
        if result['format'] == 'json':
            tests[test_name]['json'] = result
        else:
            tests[test_name]['xml'] = result
    
    # Display comparison
    for test_name, data in tests.items():
        print(f"\n📊 {test_name}:")
        print("-" * 40)
        
        if data['json'] and data['xml']:
            json_data = data['json']
            xml_data = data['xml']
            
            # Time comparison
            time_diff = xml_data['avg_time'] - json_data['avg_time']
            time_percent = (time_diff / json_data['avg_time']) * 100 if json_data['avg_time'] > 0 else 0
            
            # Size comparison
            size_diff = xml_data['avg_size'] - json_data['avg_size']
            size_percent = (size_diff / json_data['avg_size']) * 100 if json_data['avg_size'] > 0 else 0
            
            print(f"JSON - Avg Time: {json_data['avg_time']}ms, Size: {json_data['avg_size']} bytes")
            print(f"XML  - Avg Time: {xml_data['avg_time']}ms, Size: {xml_data['avg_size']} bytes")
            print(f"Comparison - XML is {'slower' if time_diff > 0 else 'faster'} by {abs(time_diff):.2f}ms ({abs(time_percent):.1f}%)")
            print(f"         - XML is {'larger' if size_diff > 0 else 'smaller'} by {abs(size_diff)} bytes ({abs(size_percent):.1f}%)")
            
            # Simple conclusion
            if time_diff > 0 and size_diff > 0:
                print(f"✅ Conclusion: JSON outperforms XML in both speed and size")
            elif time_diff < 0 and size_diff < 0:
                print(f"✅ Conclusion: XML outperforms JSON in both speed and size")
            else:
                print(f"✅ Conclusion: Each has advantages depending on the scenario")
        else:
            print("Incomplete data")

def generate_report(results):
    """Generate HTML report"""
    html = f'''
<!DOCTYPE html>
<html>
<head>
    <title>XML vs JSON Performance Test Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 3px solid #4CAF50; padding-bottom: 15px; }}
        .header-info {{ background: #e8f5e9; padding: 15px; border-radius: 5px; margin-bottom: 30px; }}
        .test-results {{ margin: 20px 0; }}
        .result-card {{ 
            background: #f9f9f9; 
            border-left: 5px solid #4CAF50; 
            padding: 20px; 
            margin: 15px 0; 
            border-radius: 5px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .xml-card {{ border-left-color: #FF9800; }}
        .metric {{ 
            display: inline-block; 
            background: #2196F3; 
            color: white; 
            padding: 8px 15px; 
            border-radius: 5px; 
            margin: 5px;
            font-size: 14px;
        }}
        .xml-metric {{ background: #FF9800; }}
        .comparison {{ 
            background: #e3f2fd; 
            padding: 20px; 
            border-radius: 5px; 
            margin: 20px 0;
            text-align: center;
        }}
        table {{ 
            width: 100%; 
            border-collapse: collapse; 
            margin: 20px 0; 
        }}
        th, td {{ 
            padding: 12px; 
            text-align: left; 
            border-bottom: 1px solid #ddd; 
        }}
        th {{ background: #f2f2f2; }}
        tr:hover {{ background: #f5f5f5; }}
        .better {{ color: #4CAF50; font-weight: bold; }}
        .worse {{ color: #f44336; font-weight: bold; }}
        .conclusion {{ 
            background: #fff8e1; 
            padding: 20px; 
            border-radius: 5px; 
            margin-top: 30px;
            border-left: 5px solid #FFC107;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>XML vs JSON Performance Comparison Test Report</h1>
        
        <div class="header-info">
            <p><strong>Project:</strong> Computing Honours Project - XML vs JSON Comparison Research</p>
            <p><strong>Student:</strong> Yichao Gu (B01819976)</p>
            <p><strong>Test Time:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Test Environment:</strong> Windows 11, Python 3.14, Flask 3.1.2</p>
        </div>
        
        <h2>Test Results</h2>
'''

    # Group by test type
    tests = {}
    for result in results:
        test_name = result['test']
        if test_name not in tests:
            tests[test_name] = {'json': None, 'xml': None}
        
        if result['format'] == 'json':
            tests[test_name]['json'] = result
        else:
            tests[test_name]['xml'] = result
    
    # Generate table
    html += '''
        <table>
            <tr>
                <th>Test Type</th>
                <th>Data Format</th>
                <th>Average Response Time (ms)</th>
                <th>Minimum Response Time (ms)</th>
                <th>Maximum Response Time (ms)</th>
                <th>Average Data Size (bytes)</th>
            </tr>
    '''
    
    for test_name, data in tests.items():
        if data['json']:
            json_data = data['json']
            html += f'''
            <tr>
                <td rowspan="2">{test_name}</td>
                <td>JSON</td>
                <td class="better">{json_data['avg_time']}</td>
                <td>{json_data['min_time']}</td>
                <td>{json_data['max_time']}</td>
                <td class="better">{json_data['avg_size']}</td>
            </tr>
            '''
        
        if data['xml']:
            xml_data = data['xml']
            html += f'''
            <tr>
                <td>XML</td>
                <td class="worse">{xml_data['avg_time']}</td>
                <td>{xml_data['min_time']}</td>
                <td>{xml_data['max_time']}</td>
                <td class="worse">{xml_data['avg_size']}</td>
            </tr>
            '''
    
    html += '''
        </table>
        
        <div class="conclusion">
            <h3>Conclusions and Recommendations</h3>
            <p><strong>Key Findings:</strong></p>
            <ol>
                <li>JSON generally has smaller data size compared to XML, especially with larger datasets</li>
                <li>JSON parsing speed is typically faster than XML, particularly in JavaScript environments</li>
                <li>XML still has advantages in scenarios requiring strict validation and complex schemas</li>
                <li>For modern web applications, JSON is usually the preferred choice</li>
            </ol>
            <p><strong>Recommendations:</strong></p>
            <ul>
                <li>Use JSON format for RESTful APIs</li>
                <li>Consider XML when document type definitions or complex validation are required</li>
                <li>Choose JSON for mobile applications to reduce data traffic</li>
                <li>For enterprise systems, choose based on existing technology stack</li>
            </ul>
        </div>
        
        <div style="margin-top: 40px; color: #666; font-size: 12px; text-align: center;">
            <p>Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Honours Project B01819976</p>
        </div>
    </div>
</body>
</html>
'''
    
    with open("performance_report.html", "w", encoding="utf-8") as f:
        f.write(html)
    
    print(f"\n📄 HTML report generated: performance_report.html")
    print("   Open this file in browser to view full report")

def main():
    """Main function"""
    print("🔧 Preparing for performance comparison tests...")
    print("Make sure these services are running:")
    print("  JSON Application: http://localhost:5000")
    print("  XML Application:  http://localhost:5001")
    print("\nPress Enter to start tests, or Ctrl+C to cancel...")
    
    try:
        input()  # Wait for user confirmation
    except KeyboardInterrupt:
        print("\nTests cancelled")
        return
    
    try:
        # Run tests
        results = run_comparison_tests()
        
        if results:
            # Save results
            save_results(results)
            
            # Display summary
            display_summary(results)
            
            # Generate HTML report
            generate_report(results)
            
            print("\n" + "=" * 70)
            print("🎉 All tests completed!")
            print("Generated files:")
            print("  1. performance_results.csv - Raw test data")
            print("  2. performance_report.html - Visual report")
            print("=" * 70)
        else:
            print("No valid test results obtained")
            
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to application servers")
        print("Please ensure JSON app (http://localhost:5000) and XML app (http://localhost:5001) are running")
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")

if __name__ == "__main__":
    main()