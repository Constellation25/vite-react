from fastapi import FastAPI
app=FastAPI(title='vite-react')
@app.get('/api/health')
def h(): return {'status':'ok','node':'vite-react'}
