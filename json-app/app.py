from flask import Flask, jsonify, request
import json
import time
import copy

app = Flask(__name__)

simple_data = {
    "name": "Test User",
    "age": 25,
    "city": "Glasgow",
    "student": True,
    "courses": ["Computer Science", "Web Development", "Database"]
}

complex_data = {
    "university": "UWS",
    "campus": "Paisley",
    "departments": [
        {
            "name": "Computing Department",
            "head": "Dr. Smith",
            "students": 250,
            "courses": [
                {"code": "COMP1001", "name": "Programming Fundamentals", "credits": 20},
                {"code": "COMP1002", "name": "Web Technologies", "credits": 20},
                {"code": "COMP1003", "name": "Database Systems", "credits": 20}
            ]
        },
        {
            "name": "Engineering Department",
            "head": "Dr. Johnson",
            "students": 180,
            "courses": [
                {"code": "ENG1001", "name": "Mechanical Principles", "credits": 20},
                {"code": "ENG1002", "name": "Electronic Circuits", "credits": 20}
            ]
        }
    ],
    "total_students": 430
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
            "id": i + 1,
            "name": f"Test User {i+1}",
            "email": f"user{i+1}@uws.ac.uk",
            "age": 20 + (i % 10),
            "department": "Computing" if i % 2 == 0 else "Engineering",
            "grades": {
                "COMP1001": 70 + (i % 30),
                "COMP1002": 65 + (i % 35),
                "COMP1003": 75 + (i % 25)
            },
            "active": True if i % 3 != 0 else False,
            "enrollment_date": f"2024-09-{str(i%30+1).zfill(2)}"
        }
        large_data["test_records"].append(record)
    
    return large_data


users_db = [
    {
        "id": 1,
        "name": "Yichao Gu",
        "email": "y.gu2@uws.ac.uk",
        "age": 22,
        "student_id": "B01819976",
        "program": "BSc (Hons) Computing",
        "enrolled": True
    },
    {
        "id": 2,
        "name": "Alex Johnson",
        "email": "a.johnson@uws.ac.uk", 
        "age": 21,
        "student_id": "B01819977",
        "program": "BSc (Hons) Software Engineering",
        "enrolled": True
    }
]

products_db = [
    {
        "id": "COMP1001",
        "name": "Programming Fundamentals",
        "description": "Introduction to programming concepts",
        "credits": 20,
        "department": "Computing",
        "price": 0,
        "available": True
    },
    {
        "id": "COMP1002", 
        "name": "Web Technologies",
        "description": "Web development with HTML, CSS, JavaScript",
        "credits": 20,
        "department": "Computing",
        "price": 0,
        "available": True
    },
    {
        "id": "ENG1001",
        "name": "Mechanical Principles",
        "description": "Fundamentals of mechanical engineering",
        "credits": 20,
        "department": "Engineering", 
        "price": 0,
        "available": True
    }
]

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>JSON Data Exchange Test - Honours Project</title>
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
                border-bottom: 2px solid #4CAF50;
                padding-bottom: 10px;
            }
            .info-box {
                background: #e8f5e9;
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
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                transition: background-color 0.3s;
            }
            button:hover {
                background-color: #45a049;
            }
            .performance-btn {
                background-color: #2196F3;
            }
            .performance-btn:hover {
                background-color: #0b7dda;
            }
            .business-btn {
                background-color: #FF9800;
            }
            .business-btn:hover {
                background-color: #e68900;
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
                background: #FF9800;
            }
            pre {
                background: #2d2d2d;
                color: #f8f8f2;
                padding: 15px;
                border-radius: 5px;
                overflow: auto;
                max-height: 400px;
            }
            .section-title {
                color: #555;
                margin-top: 25px;
                padding-bottom: 5px;
                border-bottom: 1px solid #eee;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>JSON Web Application - Honours Project</h1>
            
            <div class="info-box">
                <strong>Project:</strong> XML vs JSON Comparison | <strong>Student:</strong> Yichao Gu (B01819976)<br>
                <strong>Format:</strong> JSON | <strong>Port:</strong> 5000<br>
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
            
            <div style="margin-top: 30px; color: #666; font-size: 14px;">
                <p><strong>Application Features:</strong></p>
                <ul>
                    <li><strong>Performance Testing:</strong> Compare JSON performance with different data structures</li>
                    <li><strong>User Management:</strong> Register, view, and update user information</li>
                    <li><strong>Product Catalog:</strong> Browse available courses/products</li>
                    <li><strong>Data Exchange:</strong> All operations use JSON format for client-server communication</li>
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
                    .then(response => {
                        const networkTime = performance.now() - startTime;
                        return response.json().then(data => {
                            const totalTime = performance.now() - startTime;
                            const parseTime = totalTime - networkTime;
                            
                            displayResult({
                                testNumber: testCount,
                                operation: 'Performance Test: ' + type,
                                data: data.data,
                                metrics: {
                                    serverTime: data.time,
                                    networkTime: Math.round(networkTime),
                                    parseTime: Math.round(parseTime),
                                    totalTime: Math.round(totalTime),
                                    dataSize: data.size
                                },
                                mode: 'performance'
                            });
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
                        payload = {
                            name: "New User " + testCount,
                            email: `newuser${testCount}@uws.ac.uk`,
                            age: 20 + (testCount % 10),
                            program: "BSc (Hons) Computing"
                        };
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
                        payload = {
                            name: "Updated Name",
                            age: 23,
                            program: "Updated Program"
                        };
                        break;
                }
                
                const options = {
                    method: method,
                    headers: {
                        'Content-Type': 'application/json'
                    }
                };
                
                if (payload) {
                    options.body = JSON.stringify(payload);
                }
                
                fetch(url, options)
                    .then(response => {
                        const networkTime = performance.now() - startTime;
                        return response.json().then(data => {
                            const totalTime = performance.now() - startTime;
                            const parseTime = totalTime - networkTime;
                            
                            displayResult({
                                testNumber: testCount,
                                operation: 'Business: ' + op,
                                data: data.data || data,
                                metrics: {
                                    serverTime: data.time || 0,
                                    networkTime: Math.round(networkTime),
                                    parseTime: Math.round(parseTime),
                                    totalTime: Math.round(totalTime),
                                    dataSize: data.size || JSON.stringify(data).length
                                },
                                mode: 'business'
                            });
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
                            <span class="${isBusiness ? 'business-metric' : 'metric'}">Server Processing: ${result.metrics.serverTime}ms</span>
                            <span class="${isBusiness ? 'business-metric' : 'metric'}">Network Transfer: ${result.metrics.networkTime}ms</span>
                            <span class="${isBusiness ? 'business-metric' : 'metric'}">Frontend Parse: ${result.metrics.parseTime}ms</span>
                            <span class="${isBusiness ? 'business-metric' : 'metric'}">Total Time: ${result.metrics.totalTime}ms</span>
                            <span class="${isBusiness ? 'business-metric' : 'metric'}">Data Size: ${result.metrics.dataSize} bytes</span>
                        </div>
                    </div>
                    <pre>${JSON.stringify(result.data, null, 2)}</pre>
                `;
                
                if (testCount === 1) {
                    resultDiv.innerHTML = html;
                } else {
                    resultDiv.innerHTML = html + resultDiv.innerHTML;
                }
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
    
    response_data = {
        "data": simple_data,
        "time": 0,
        "size": 0
    }
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(simple_data, ensure_ascii=False))
    
    response_data["time"] = response_time
    response_data["size"] = data_size
    
    return jsonify(response_data)

@app.route('/api/complex')
def get_complex():
    start_time = time.time()
    
    response_data = {
        "data": complex_data,
        "time": 0,
        "size": 0
    }
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(complex_data, ensure_ascii=False))
    
    response_data["time"] = response_time
    response_data["size"] = data_size
    
    return jsonify(response_data)

@app.route('/api/large')
def get_large():
    start_time = time.time()
    large_data = generate_large_data()
    
    response_data = {
        "data": large_data,
        "time": 0,
        "size": 0
    }
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(large_data, ensure_ascii=False))
    
    response_data["time"] = response_time
    response_data["size"] = data_size
    
    return jsonify(response_data)

@app.route('/api/business/register', methods=['POST'])
def register_user():
    start_time = time.time()
    
    try:
        user_data = request.get_json()
        

        if not user_data or 'name' not in user_data or 'email' not in user_data:
            return jsonify({
                "status": "error",
                "message": "Name and email are required",
                "time": 0,
                "size": 0
            }), 400
        
        new_user = {
            "id": len(users_db) + 1,
            "name": user_data.get("name", ""),
            "email": user_data.get("email", ""),
            "age": user_data.get("age", 20),
            "student_id": f"B{str(18000000 + len(users_db) + 1).zfill(8)}",
            "program": user_data.get("program", "BSc (Hons) Computing"),
            "enrolled": True,
            "registration_date": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "active"
        }
        
        users_db.append(new_user)
        
        end_time = time.time()
        response_time = round((end_time - start_time) * 1000, 2)
        data_size = len(json.dumps(new_user, ensure_ascii=False))
        
        return jsonify({
            "status": "success",
            "message": "User registered successfully",
            "data": new_user,
            "time": response_time,
            "size": data_size
        })
        
    except Exception as e:
        end_time = time.time()
        return jsonify({
            "status": "error",
            "message": str(e),
            "time": round((end_time - start_time) * 1000, 2),
            "size": 0
        }), 500

@app.route('/api/business/users', methods=['GET'])
def get_all_users():
    """获取所有用户 - 对应数据查看功能"""
    start_time = time.time()
    
    response_data = {
        "status": "success",
        "count": len(users_db),
        "data": users_db,
        "time": 0,
        "size": 0
    }
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(users_db, ensure_ascii=False))
    
    response_data["time"] = response_time
    response_data["size"] = data_size
    
    return jsonify(response_data)

@app.route('/api/business/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """获取特定用户"""
    start_time = time.time()
    
    user = next((u for u in users_db if u["id"] == user_id), None)
    
    if not user:
        return jsonify({
            "status": "error",
            "message": f"User with ID {user_id} not found",
            "time": round((time.time() - start_time) * 1000, 2),
            "size": 0
        }), 404
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(user, ensure_ascii=False))
    
    return jsonify({
        "status": "success",
        "data": user,
        "time": response_time,
        "size": data_size
    })

@app.route('/api/business/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """更新用户信息 - 对应中期报告中的Data Update Module"""
    start_time = time.time()
    
    try:
        update_data = request.get_json()
        

        user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), -1)
        
        if user_index == -1:
            return jsonify({
                "status": "error",
                "message": f"User with ID {user_id} not found",
                "time": round((time.time() - start_time) * 1000, 2),
                "size": 0
            }), 404
        

        if update_data:
            for key, value in update_data.items():
                if key in users_db[user_index]:
                    users_db[user_index][key] = value
        
        users_db[user_index]["last_updated"] = time.strftime("%Y-%m-%d %H:%M:%S")
        
        end_time = time.time()
        response_time = round((end_time - start_time) * 1000, 2)
        data_size = len(json.dumps(users_db[user_index], ensure_ascii=False))
        
        return jsonify({
            "status": "success",
            "message": f"User {user_id} updated successfully",
            "data": users_db[user_index],
            "time": response_time,
            "size": data_size
        })
        
    except Exception as e:
        end_time = time.time()
        return jsonify({
            "status": "error",
            "message": str(e),
            "time": round((end_time - start_time) * 1000, 2),
            "size": 0
        }), 500

@app.route('/api/business/products', methods=['GET'])
def get_all_products():
    """获取所有产品 - 对应中期报告中的Product Catalogue Module"""
    start_time = time.time()
    
    response_data = {
        "status": "success",
        "count": len(products_db),
        "data": products_db,
        "time": 0,
        "size": 0
    }
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(products_db, ensure_ascii=False))
    
    response_data["time"] = response_time
    response_data["size"] = data_size
    
    return jsonify(response_data)

@app.route('/api/business/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """获取特定产品"""
    start_time = time.time()
    
    product = next((p for p in products_db if p["id"] == product_id), None)
    
    if not product:
        return jsonify({
            "status": "error",
            "message": f"Product with ID {product_id} not found",
            "time": round((time.time() - start_time) * 1000, 2),
            "size": 0
        }), 404
    
    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)
    data_size = len(json.dumps(product, ensure_ascii=False))
    
    return jsonify({
        "status": "success",
        "data": product,
        "time": response_time,
        "size": data_size
    })

if __name__ == '__main__':
    print("=" * 70)
    print("JSON WEB APPLICATION SERVER - Honours Project")
    print("=" * 70)
    print("Access URL: http://localhost:5000")
    print("\nPerformance Testing Endpoints:")
    print("  http://localhost:5000/api/simple   - Simple Data Test")
    print("  http://localhost:5000/api/complex  - Complex Data Test")
    print("  http://localhost:5000/api/large    - Large Dataset Test")
    print("\nBusiness Function Endpoints:")
    print("  POST http://localhost:5000/api/business/register  - User Registration")
    print("  GET  http://localhost:5000/api/business/users     - View All Users")
    print("  GET  http://localhost:5000/api/business/products  - View Product Catalog")
    print("  PUT  http://localhost:5000/api/business/users/1   - Update User")
    print("\nApplication now includes both performance testing AND business functions")
    print("Press Ctrl+C to stop server")
    print("=" * 70)
    
    app.run(debug=True, port=5000, use_reloader=False)