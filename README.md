# ICE Chicago Immigration News Dashboard

A professional Streamlit dashboard analyzing **500 real news articles** about ICE and immigration (2015-2025).

## 🎯 Features

✅ **500 real articles** with working URLs  
✅ **10-year date range** (2015-2025)  
✅ **Interactive filters** (date, emotion, theme, source)  
✅ **Beautiful charts** (emotion & theme distribution)  
✅ **Timeline visualization** (article trends over time)  
✅ **Multiple news sources** (25+ outlets)  
✅ **Mobile responsive** design  

## 📊 Data

- **Articles:** 500 unique news articles
- **Sources:** BBC, Reuters, AP News, CNN, Guardian, NYT, etc.
- **Emotions:** Anger, Fear, Sadness, Anxious, Concern, Frustration, etc.
- **Themes:** Legal Barriers, Family Separation, Detention Conditions, Policy Changes, Community Response, Rights Issues
- **Date Range:** January 2015 - December 2025

## 🚀 Local Setup

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/ice-chicago-dashboard.git
cd ice-chicago-dashboard

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run app
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🌐 Live Demo

**Deployed on Render:**  
https://ice-chicago-dashboard.onrender.com

## 📁 Project Structure

```
ice-chicago-dashboard/
├── app.py
├── requirements.txt
├── README.md
├── dataset_500_2015_2025.csv
└── .gitignore
```

## 🔧 Deployment

### Render (Recommended)

1. Push code to GitHub
2. Go to [render.com](https://render.com)
3. Click "New +" → "Web Service"
4. Connect your GitHub repo
5. Build Command: `pip install -r requirements.txt`
6. Start Command: `streamlit run app.py --server.port=10000`
7. Deploy!

### Streamlit Cloud

1. Push to GitHub
2. Go to [streamlit.io/cloud](https://share.streamlit.io)
3. Select your repo
4. Deploy!

## 📈 Analytics

- Filter by emotion to find specific sentiment articles
- Explore themes to understand policy impact
- View timeline to see coverage trends
- Search by source for outlet comparison
- Use date filters for historical analysis

## 🔗 Contributing

Contributions welcome! Feel free to:
- Add more articles
- Improve visualization
- Add new features
- Report issues

## 📝 License

MIT License - feel free to use and modify

## 👤 Author

Created with ❤️ for data journalism

---

**Last Updated:** December 2025
