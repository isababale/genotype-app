# 🧬 Genotype Compatibility Checker

A simple web application to check genotype compatibility between couples and understand the genetic risks for sickle cell disease in offspring.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 🎯 About

This tool helps couples understand the genetic compatibility of their blood genotypes (AA, AS, SS) and the probability of having children with sickle cell disease. It provides:

- Instant compatibility assessment
- Risk level indication
- Probability breakdown for offspring genotypes
- Educational information about sickle cell trait and disease

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/genotype-checker.git
cd genotype-checker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 📖 How to Use

1. Select the genotype for Person 1 from the dropdown (AA, AS, or SS)
2. Select the genotype for Person 2 from the dropdown
3. Click "Check Compatibility"
4. View the results showing:
   - Compatibility status
   - Risk level
   - Probability of different genotypes in children

## 🧬 Genotype Information

- **AA**: Normal hemoglobin (no sickle cell trait)
- **AS**: Sickle cell trait (carrier, usually asymptomatic)
- **SS**: Sickle cell disease (can cause health complications)

### Compatibility Matrix

| Person 1 | Person 2 | SS Risk | Status |
|----------|----------|---------|--------|
| AA | AA | 0% | ✅ Compatible |
| AA | AS | 0% | ✅ Compatible |
| AA | SS | 0% | ✅ Compatible |
| AS | AS | 25% | ⚠️ Moderate Risk |
| AS | SS | 50% | ❌ High Risk |
| SS | SS | 100% | ❌ Very High Risk |

## 🎨 Features

- ✅ Simple and intuitive interface
- ✅ Color-coded risk indicators
- ✅ Probability calculations for offspring
- ✅ Educational content about genotypes
- ✅ Mobile-responsive design
- ✅ Clear medical disclaimers

## 🛠️ Technology Stack

- **Framework**: Streamlit
- **Language**: Python 3
- **Deployment**: Streamlit Cloud

## 🌐 Deployment

### Deploy to Streamlit Cloud (Free & Easy)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository, branch, and `app.py`
6. Click "Deploy"

Your app will be live at: `https://your-app-name.streamlit.app`

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

## ⚠️ Medical Disclaimer

**IMPORTANT**: This tool is for educational and informational purposes only. It does not replace professional genetic counseling or medical advice. Always consult with a qualified healthcare provider or genetic counselor for personalized medical guidance regarding genetic conditions and family planning decisions.

## 🧪 Testing

Test all combinations to ensure accuracy:
```bash
# Run the app and test these combinations:
AA × AA → Expected: 100% AA, 0% AS, 0% SS
AA × AS → Expected: 50% AA, 50% AS, 0% SS
AA × SS → Expected: 0% AA, 100% AS, 0% SS
AS × AS → Expected: 25% AA, 50% AS, 25% SS
AS × SS → Expected: 0% AA, 50% AS, 50% SS
SS × SS → Expected: 0% AA, 0% AS, 100% SS
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Future Enhancements

- [ ] Add AC genotype support (Hemoglobin C)
- [ ] Include Punnett square visualization
- [ ] Multi-language support (French, Spanish, etc.)
- [ ] Export results as PDF
- [ ] Add more genetic conditions (thalassemia, etc.)
- [ ] Integration with genetic counseling resources
- [ ] Mobile app version

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Streamlit for the amazing framework
- The medical and genetic counseling community
- All users who provide feedback to improve this tool

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Email: your.email@example.com

## 📚 Resources

- [Sickle Cell Disease - CDC](https://www.cdc.gov/sickle-cell/)
- [Genetic Counseling](https://www.nsgc.org/)
- [WHO - Sickle Cell Disease](https://www.who.int/news-room/fact-sheets/detail/sickle-cell-disease)

---

**⭐ Star this repo if you find it helpful!**

Made with ❤️ for couples making informed family planning decisions
```

## 📁 Your Complete Project Structure
```
genotype-checker/
│
├── app.py                 # Your main application file
├── requirements.txt       # Python dependencies (this file)
└── README.md             # Project documentation (this file)