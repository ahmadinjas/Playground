
from flask import Flask , render_template
app = Flask(__name__) 


@app.route('/play')
def play():
  return render_template('index.html', num=3)


@app.route('/play/<int:id>')
def playlevel2(id):
  return render_template('index.html' , num=id) 

@app.route('/play/<int:id>/<color>')
def playlevel3(id ,color):
  return render_template('index.html', num=id , color=color)





if __name__=='__main__': 
  app.run(debug=True) 
