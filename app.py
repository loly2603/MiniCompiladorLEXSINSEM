from flask import Flask, render_template, request
from compiler import lexer, parser, semantic_analysis, generate_intermediate_code

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = {}
    if request.method == "POST":
        #Normalizar saltos de línea para evitar errores léxicos
        code = request.form["code"].replace('\r\n', '\n').replace('\r', '\n')
        try:
            tokens = lexer(code)
            ast = parser(tokens)
            symbols = semantic_analysis(ast)
            intermediate = generate_intermediate_code(ast)

            result = {
                "tokens": tokens,
                "ast": ast,
                "symbols": symbols,
                "intermediate": intermediate,
                "code": code
            }
        except Exception as e:
            result = {"error": str(e), "code": code}
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)