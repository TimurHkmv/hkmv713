from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import json

from models import db, Record
import config

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(config)
    db.init_app(app)
    with app.app_context():
        db.create_all()
    @app.route("/", methods=["GET", "POST"])
    def upload():
        if request.method == "GET":
            return render_template("upload.html")
        
        file = request.files.get("json_file")
        if not file:
            flash("File not chosen", "err")
            return redirect(url_for("upload"))
            
        try:
            data = json.load(file)
        except Exception:
            flash("Incorrent JSON", "err")
            return redirect(url_for("upload"))
            
        if not isinstance(data, list):
            flash("JSON must be list of object", "err")
            return redirect(url_for("upload"))
        
        errors: list[str] = []
        records: list[Record] = []
        
        for idx, item in enumerate(data):
            if not isinstance(item, dict):
                errors.append(f"Element #{idx} isn't an object")
                continue
            
            name = item.get("name")
            date_str = item.get("date")
            
            if name is None or date_str is None:
                erros.append(f"Name or date not founded for element #{idx}")
                continue
            
            if not isinstance(name, str):
                errors.append(f"Name isn't a string for element #{idx}")
                continue
            
            if len(name) >= 50:
                errors.append(f"name lenght >= 50 symbols for element #{idx}")
                continue
                
            if not isinstance(date_str, str):
                errors.append(f"date isn't a string for element #{idx}")
                continue
                
            try:
                dt = datetime.strptime(date_str, "%Y-%m-%d_%H:%M")
            except ValueError:
                errors.append(f"wrong date format for element #{idx}")
                continue
            
            records.append(Record(name=name, date=dt))
            
        if errors:
            for e in errors:
                flash(e, "error")
            return redirect(url_for("upload"))
            
        for r in records:
            db.session.add(r)
        db.session.commit()
        flash(f"Successfully saved lines: {len(records)}", "success")
        return redirect(url_for("upload"))
    @app.route("/records")
    def records_view():
        all_records = Record.query.order_by(Record.date.desc()).all()
        return render_template("list.html", records=all_records)
    
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
    
        
