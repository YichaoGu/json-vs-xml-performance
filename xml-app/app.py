from flask import Flask, Response, request
import xml.etree.ElementTree as ET
import time

app = Flask(__name__)

simple_data = {
    "name": "Test User",
    "age": "25",
    "city": "Glasgow",
    "student": "true",
    "courses": ["Computer Science", "Web Development", "Database"]
}

complex_data = {
    "university": "UWS",
    "campus": "Paisley",
    "departments": [
        {
            "name": "Computing Department",
            "head": "Dr. Smith",
            "students": "250",
            "courses": [
                {"code": "COMP1001", "name": "Programming Fundamentals", "credits": "20"},
                {"code": "COMP1002", "name": "Web Technologies", "credits": "20"},
                {"code": "COMP1003", "name": "Database Systems", "credits": "20"}
            ]
        },
        {
            "name": "Engineering Department",
            "head": "Dr. Johnson",
            "students": "180",
            "courses": [
                {"code": "ENG1001", "name": "Mechanical Principles", "credits": "20"},
                {"code": "ENG1002", "name": "Electronic Circuits", "credits": "20"}
            ]
        }
    ],
    "total_students": "430"
}

def generate_large_data():
    large_data = {
        "project": "XML vs JSON Performance Comparison Research",
        "author": "Yichao Gu",
        "student_id": "B01819976",
        "test_records": []
    }
    
    for i in range(100):
        record = {
            "id": str(i + 1),
            "name": f"Test User {i+1}",
            "email": f"user{i+1}@uws.ac.uk",
            "age": str(20 + (i % 10)),
            "department": "Computing" if i % 2 == 0 else "Engineering",
            "grades": {
                "COMP1001": str(70 + (i % 30)),
                "COMP1002": str(65 + (i % 35)),
                "COMP1003": str(75 + (i % 25))
            },
            "active": "true" if i % 3 != 0 else "false",
            "enrollment_date": f"2024-09-{str(i%30+1).zfill(2)}"
        }
        large_data["test_records"].append(record)
    
    return large_data

users_db = [
    {
        "id": "1",
        "name": "Yichao Gu",
        "email": "y.gu2@uws.ac.uk",
        "age": "22",
        "student_id": "B01819976",
        "program": "BSc (Hons) Computing",
        "enrolled": "true"
    },
    {
        "id": "2",
        "name": "Alex Johnson",
        "email": "a.johnson@uws.ac.uk", 
        "age": "21",
        "student_id": "B01819977",
        "program": "BSc (Hons) Software Engineering",
        "enrolled": "true"
    }
]

products_db = [
    {
        "id": "COMP1001",
        "name": "Programming Fundamentals",
        "description": "Introduction to programming concepts",
        "credits": "20",
        "department": "Computing",
        "price": "0",
        "available": "true"
    },
    {
        "id": "COMP1002", 
        "name": "Web Technologies",
        "description": "Web development with HTML, CSS, JavaScript",
        "credits": "20",
        "department": "Computing",
        "price": "0",
        "available": "true"
    },
    {
        "id": "ENG1001",
        "name": "Mechanical Principles",
        "description": "Fundamentals of mechanical engineering",
        "credits": "20",
        "department": "Engineering", 
        "price": "0",
        "available": "true"
    }
]

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>XML Data Exchange Test - Honours Project</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            border-bottom: 2px solid #FF9800;
            padding-bottom: 10px;
        }
        .info-box {
            background: #fff3e0;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }
        .button-group {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 20px;
        }
        button {
            padding: 12px 24px;
            background-color: #FF9800;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            transition: background-color 0.3s;
        }
        button:hover {
            background-color: #F57C00;
        }
        .performance-btn {
            background-color: #2196F3;
        }
        .performance-btn:hover {
            background-color: #0b7dda;
        }
        .business-btn {
            background-color: #9C27B0;
        }
        .business-btn:hover {
            background-color: #7b1fa2;
        }
        #result {
            margin-top: 20px;
            padding: 20px;
            background-color: #f9f9f9;
            border: 1px solid #ddd;
            border-radius: 5px;
            min-height: 200px;
            overflow: auto;
        }
        .metric {
            display: inline-block;
            background: #2196F3;
            color: white;
            padding: 5px 10px;
            border-radius: 3px;
            margin: 5px;
        }
        .business-metric {
            background: #9C27B0;
        }
        pre {
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow: auto;
            max-height: 400px;
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        .section-title {
            color: #555;
            margin-top: 25px;
            padding-bottom: 5px;
            border-bottom: 1px solid #eee;
        }
        .comparison {
            background: #e3f2fd;
            padding: 15px;
            border-radius: 5px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>XML Web Application - Honours Project</h1>
        
        <div class="info-box">
            <strong>Project:</strong> XML vs JSON Comparison | <strong>Student:</strong> Yichao Gu (B01819976)<br>
            <strong>Format:</strong> XML | <strong>Port:</strong> 5001<br>
            <strong>Mode:</strong> <span id="currentMode">Performance Testing</span>
        </div>
        
        <h3 class="section-title">Performance Testing</h3>
        <div class="button-group">
            <button class="performance-btn" onclick="testData('simple')">Test Simple Data</button>
            <button class="performance-btn" onclick="testData('complex')">Test Complex Data</button>
            <button class="performance-btn" onclick="testData('large')">Test Large Dataset</button>
        </div>
        
        <h3 class="section-title">Business Functions</h3>
        <div class="button-group">
            <button class="business-btn" onclick="businessOperation('register')">User Registration</button>
            <button class="business-btn" onclick="businessOperation('users')">View All Users</button>
            <button class="business-btn" onclick="businessOperation('products')">View Products</button>
            <button class="business-btn" onclick="businessOperation('update')">Update User</button>
        </div>
        
        <div class="button-group">
            <button onclick="clearResults()" style="background-color: #f44336;">Clear Results</button>
        </div>
        
        <div id="result">
            <p>Select an operation above to begin...</p>
        </div>
        
        <div class="comparison">
            <p><strong>XML Application Features:</strong></p>
            <ul>
                <li><strong>Performance Testing:</strong> Compare XML performance with different data structures</li>
                <li><strong>User Management:</strong> Register, view, and update user information using XML format</li>
                <li><strong>Product Catalog:</strong> Browse available courses/products in XML format</li>
                <li><strong>Data Exchange:</strong> All operations use XML format for client-server communication</li>
                <li><strong>Strict Syntax:</strong> Requires closing tags, supports namespaces and complex schemas</li>
            </ul>
        </div>
    </div>
    
    <script>
        let testCount = 0;
        let currentMode = 'performance';
        
        function setMode(mode) {
            currentMode = mode;
            document.getElementById('currentMode').textContent = 
                mode === 'performance' ? 'Performance Testing' : 'Business Operations';
        }
        
        function testData(type) {
            setMode('performance');
            testCount++;
            const startTime = performance.now();
            
            fetch(`/api/${type}`)
                .then(response => response.text())
                .then(xmlText => {
                    const totalTime = Math.round(performance.now() - startTime);
                    
                    // 简单显示结果
                    displayResult({
                        testNumber: testCount,
                        operation: 'Performance Test: ' + type,
                        content: xmlText,
                        metrics: {
                            totalTime: totalTime,
                            dataSize: xmlText.length
                        },
                        mode: 'performance'
                    });
                })
                .catch(error => {
                    document.getElementById('result').innerHTML = 
                        `<div style="color: red;">Error: ${error.message}</div>`;
                });
        }
        
        function businessOperation(op) {
            setMode('business');
            testCount++;
            const startTime = performance.now();
            
            let url = '';
            let method = 'GET';
            let payload = null;
            
            switch(op) {
                case 'register':
                    url = '/api/business/register';
                    method = 'POST';
                    payload = `<?xml version="1.0" encoding="UTF-8"?>
<user>
    <name>New User ${testCount}</name>
    <email>newuser${testCount}@uws.ac.uk</email>
    <age>20</age>
    <program>BSc (Hons) Computing</program>
</user>`;
                    break;
                case 'users':
                    url = '/api/business/users';
                    break;
                case 'products':
                    url = '/api/business/products';
                    break;
                case 'update':
                    url = '/api/business/users/1';
                    method = 'PUT';
                    payload = `<?xml version="1.0" encoding="UTF-8"?>
<user>
    <name>Updated Name</name>
    <age>23</age>
</user>`;
                    break;
            }
            
            const options = {
                method: method,
                headers: {
                    'Content-Type': 'application/xml'
                }
            };
            
            if (payload) {
                options.body = payload;
            }
            
            fetch(url, options)
                .then(response => response.text())
                .then(xmlText => {
                    const totalTime = Math.round(performance.now() - startTime);
                    
                    displayResult({
                        testNumber: testCount,
                        operation: 'Business: ' + op,
                        content: xmlText,
                        metrics: {
                            totalTime: totalTime,
                            dataSize: xmlText.length
                        },
                        mode: 'business'
                    });
                })
                .catch(error => {
                    document.getElementById('result').innerHTML = 
                        `<div style="color: red;">Error: ${error.message}</div>`;
                });
        }
        
        function displayResult(result) {
            const resultDiv = document.getElementById('result');
            const isBusiness = result.mode === 'business';
            
            const html = `
                <div style="margin-bottom: 20px; border-bottom: 1px solid #eee; padding-bottom: 10px;">
                    <h3>Operation #${result.testNumber}: ${result.operation}</h3>
                    <div>
                        <span class="${isBusiness ? 'business-metric' : 'metric'}">Total Time: ${result.metrics.totalTime}ms</span>
                        <span class="${isBusiness ? 'business-metric' : 'metric'}">Data Size: ${result.metrics.dataSize} bytes</span>
                    </div>
                </div>
                <pre>${escapeHtml(result.content)}</pre>
            `;
            
            if (testCount === 1) {
                resultDiv.innerHTML = html;
            } else {
                resultDiv.innerHTML = html + resultDiv.innerHTML;
            }
        }
        
        function escapeHtml(text) {
            return text.replace(/&/g, '&amp;')
                      .replace(/</g, '&lt;')
                      .replace(/>/g, '&gt;');
        }
        
        function clearResults() {
            document.getElementById('result').innerHTML = '<p>Select an operation above to begin...</p>';
            testCount = 0;
        }
    </script>
</body>
</html>
'''

@app.route('/api/simple')
def get_simple():
    start_time = time.time()
    
    root = ET.Element("response")
    data_elem = ET.SubElement(root, "data")
    for key, value in simple_data.items():
        if isinstance(value, list):
            list_elem = ET.SubElement(data_elem, key)
            for item in value:
                item_elem = ET.SubElement(list_elem, "item")
                item_elem.text = item
        else:
            elem = ET.SubElement(data_elem, key)
            elem.text = str(value)
    
    response_time = round((time.time() - start_time) * 1000, 2)
    ET.SubElement(root, "server_time").text = str(response_time)
    ET.SubElement(root, "data_type").text = "simple"
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    ET.SubElement(root, "data_size").text = str(len(xml_str))
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    return Response(xml_str, mimetype='text/xml')

@app.route('/api/complex')
def get_complex():
    start_time = time.time()
    
    root = ET.Element("response")
    data_elem = ET.SubElement(root, "data")
    
    ET.SubElement(data_elem, "university").text = complex_data["university"]
    ET.SubElement(data_elem, "campus").text = complex_data["campus"]
    
    departments_elem = ET.SubElement(data_elem, "departments")
    for dept in complex_data["departments"]:
        dept_elem = ET.SubElement(departments_elem, "department")
        ET.SubElement(dept_elem, "name").text = dept["name"]
        ET.SubElement(dept_elem, "head").text = dept["head"]
        ET.SubElement(dept_elem, "students").text = dept["students"]
        
        courses_elem = ET.SubElement(dept_elem, "courses")
        for course in dept["courses"]:
            course_elem = ET.SubElement(courses_elem, "course")
            ET.SubElement(course_elem, "code").text = course["code"]
            ET.SubElement(course_elem, "name").text = course["name"]
            ET.SubElement(course_elem, "credits").text = course["credits"]
    
    ET.SubElement(data_elem, "total_students").text = complex_data["total_students"]
    
    response_time = round((time.time() - start_time) * 1000, 2)
    ET.SubElement(root, "server_time").text = str(response_time)
    ET.SubElement(root, "data_type").text = "complex"
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    ET.SubElement(root, "data_size").text = str(len(xml_str))
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    return Response(xml_str, mimetype='text/xml')

@app.route('/api/large')
def get_large():
    start_time = time.time()
    large_data = generate_large_data()
    
    root = ET.Element("response")
    data_elem = ET.SubElement(root, "data")
    
    ET.SubElement(data_elem, "project").text = large_data["project"]
    ET.SubElement(data_elem, "author").text = large_data["author"]
    ET.SubElement(data_elem, "student_id").text = large_data["student_id"]
    
    records_elem = ET.SubElement(data_elem, "test_records")
    for record in large_data["test_records"]:
        record_elem = ET.SubElement(records_elem, "record")
        for key, value in record.items():
            if key == "grades":
                grades_elem = ET.SubElement(record_elem, "grades")
                for subject, score in value.items():
                    grade_elem = ET.SubElement(grades_elem, "grade")
                    ET.SubElement(grade_elem, "subject").text = subject
                    ET.SubElement(grade_elem, "score").text = score
            else:
                elem = ET.SubElement(record_elem, key)
                elem.text = str(value)
    
    response_time = round((time.time() - start_time) * 1000, 2)
    ET.SubElement(root, "server_time").text = str(response_time)
    ET.SubElement(root, "data_type").text = "large"
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    ET.SubElement(root, "data_size").text = str(len(xml_str))
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    return Response(xml_str, mimetype='text/xml')

@app.route('/api/business/register', methods=['POST'])
def register_user():
    start_time = time.time()
    
    try:
        xml_data = request.data.decode('utf-8')
        root = ET.fromstring(xml_data)
        
        user_data = {}
        for elem in root:
            user_data[elem.tag] = elem.text
        
        new_user = {
            "id": str(len(users_db) + 1),
            "name": user_data.get("name", ""),
            "email": user_data.get("email", ""),
            "age": user_data.get("age", "20"),
            "student_id": f"B{18000000 + len(users_db) + 1}",
            "program": user_data.get("program", "Computing"),
            "enrolled": "true"
        }
        
        users_db.append(new_user)
        
        root = ET.Element("response")
        ET.SubElement(root, "status").text = "success"
        
        data_elem = ET.SubElement(root, "data")
        for key, value in new_user.items():
            elem = ET.SubElement(data_elem, key)
            elem.text = str(value)
        
        response_time = round((time.time() - start_time) * 1000, 2)
        ET.SubElement(root, "server_time").text = str(response_time)
        
        xml_str = ET.tostring(root, encoding='unicode', method='xml')
        return Response(xml_str, mimetype='text/xml')
        
    except Exception as e:
        root = ET.Element("response")
        ET.SubElement(root, "status").text = "error"
        ET.SubElement(root, "message").text = str(e)
        xml_str = ET.tostring(root, encoding='unicode', method='xml')
        return Response(xml_str, mimetype='text/xml'), 500

@app.route('/api/business/users', methods=['GET'])
def get_all_users():
    start_time = time.time()
    
    root = ET.Element("response")
    ET.SubElement(root, "status").text = "success"
    
    users_elem = ET.SubElement(root, "users")
    for user in users_db:
        user_elem = ET.SubElement(users_elem, "user")
        for key, value in user.items():
            elem = ET.SubElement(user_elem, key)
            elem.text = str(value)
    
    response_time = round((time.time() - start_time) * 1000, 2)
    ET.SubElement(root, "server_time").text = str(response_time)
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    return Response(xml_str, mimetype='text/xml')

@app.route('/api/business/products', methods=['GET'])
def get_all_products():
    start_time = time.time()
    
    root = ET.Element("response")
    ET.SubElement(root, "status").text = "success"
    
    products_elem = ET.SubElement(root, "products")
    for product in products_db:
        product_elem = ET.SubElement(products_elem, "product")
        for key, value in product.items():
            elem = ET.SubElement(product_elem, key)
            elem.text = str(value)
    
    response_time = round((time.time() - start_time) * 1000, 2)
    ET.SubElement(root, "server_time").text = str(response_time)
    
    xml_str = ET.tostring(root, encoding='unicode', method='xml')
    return Response(xml_str, mimetype='text/xml')

@app.route('/api/business/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    start_time = time.time()
    
    try:
        xml_data = request.data.decode('utf-8')
        update_root = ET.fromstring(xml_data)
        
        update_data = {}
        for elem in update_root:
            update_data[elem.tag] = elem.text
        
        user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), -1)
        
        if user_index != -1 and update_data:
            for key, value in update_data.items():
                if key in users_db[user_index]:
                    users_db[user_index][key] = value
        
        root = ET.Element("response")
        ET.SubElement(root, "status").text = "success"
        ET.SubElement(root, "message").text = f"User {user_id} updated"
        
        response_time = round((time.time() - start_time) * 1000, 2)
        ET.SubElement(root, "server_time").text = str(response_time)
        
        xml_str = ET.tostring(root, encoding='unicode', method='xml')
        return Response(xml_str, mimetype='text/xml')
        
    except Exception as e:
        root = ET.Element("response")
        ET.SubElement(root, "status").text = "error"
        ET.SubElement(root, "message").text = str(e)
        xml_str = ET.tostring(root, encoding='unicode', method='xml')
        return Response(xml_str, mimetype='text/xml'), 500

if __name__ == '__main__':
    print("=" * 70)
    print("XML WEB APPLICATION SERVER - Honours Project")
    print("=" * 70)
    print("Access URL: http://localhost:5001")
    print("\nPerformance Testing Endpoints:")
    print("  http://localhost:5001/api/simple   - Simple Data Test")
    print("  http://localhost:5001/api/complex  - Complex Data Test")
    print("  http://localhost:5001/api/large    - Large Dataset Test")
    print("\nBusiness Function Endpoints (XML Format):")
    print("  POST http://localhost:5001/api/business/register  - User Registration")
    print("  GET  http://localhost:5001/api/business/users     - View All Users")
    print("  GET  http://localhost:5001/api/business/products  - View Product Catalog")
    print("  PUT  http://localhost:5001/api/business/users/1   - Update User")
    print("=" * 70)
    
    app.run(debug=True, port=5001, use_reloader=False)