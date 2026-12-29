# Django Calculator

This is a simple **calculator** web application built using **Django**. It provides a REST API for performing basic arithmetic operations like addition, subtraction, multiplication, and division.

## **Features**
- Perform basic arithmetic operations: **Addition, Subtraction, Multiplication, Division**
- REST API powered by Django
- Frontend for user interaction

---

## **Installation & Setup**
### **1. Clone the Repository**
```sh
git clone https://github.com/umeshyadav7988/Django_Calculator.git
cd Django_Calculator
```

### **2. Create & Activate Virtual Environment**
```sh
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### **3. Install Dependencies**
```sh
python -m pip install Django
```

### **4. Enter the Django project and check configuration**
```sh
cd calculator_project
python manage.py check
```

**Current checkout limitation:** There is no `requirements.txt` or pinned Django version, and `calculator_project/settings.py` currently only defines `INSTALLED_APPS`. Complete the missing Django settings (including `SECRET_KEY`, database, middleware, URL configuration and templates) before running the development server or migrations. Keep any real secret key out of version control.

Once the settings are complete and `check` passes:
```sh
python manage.py migrate
```

### **5. Run the Server**
```sh
python manage.py runserver
```
With a working configuration, the development server listens at **http://127.0.0.1:8000/**. The calculator endpoint is `/api/calculate/`; there is no root page route. `Frontend/index.html` is a standalone page, and the API does not currently configure cross-origin requests. The curl example below can be used to exercise the API without relying on browser CORS.

---

## **API Endpoints**
| Method | Endpoint               | Description |
|--------|------------------------|-------------|
| POST   | `/api/calculate/`      | Perform calculations |

### **Example Request**
```sh
curl -X POST http://127.0.0.1:8000/api/calculate/ \
     -H "Content-Type: application/json" \
     -d '{"num1": 10, "num2": 5, "operation": "add"}'
```

### **Example Response**
```json
{
  "result": 15
}
```

---

## **Validation**
The arithmetic logic has dependency-free unit tests for all four operations, numeric strings, missing or invalid values, division by zero and non-finite results. From the repository root:

```sh
cd calculator_project
python -m unittest calculator.test_calculations -v
```

For API clients, malformed JSON, non-object payloads, missing or invalid operands, unsupported operations and division by zero return a JSON error with HTTP 400. Non-POST requests return HTTP 405.

---

## **Contributing**
Contributions are welcome! Follow these steps:
1. Fork the repository
2. Create a new branch (`git checkout -b feature-branch`)
3. Commit your changes (`git commit -m "Add new feature"`)
4. Push to the branch (`git push origin feature-branch`)
5. Open a Pull Request

---

## **Contact**
📧 Email: [umeshyadav7988@gmail.com](mailto:umeshyadav7988@gmail.com)  
🔗 GitHub: [umeshyadav7988](https://github.com/umeshyadav7988)

---

## **License**
No `LICENSE` file is currently present in this checkout; confirm licensing before reusing or redistributing it.

