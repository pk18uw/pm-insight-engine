# 🎯 PM Insight Engine - Competitive Intelligence Dashboard

A powerful web application that generates AI-powered competitive intelligence analysis for any product category or company using Anthropic's Claude API.

## Features

- **AI-Powered Analysis**: Leverages Claude 4.6 to generate comprehensive competitive insights
- **Structured Intelligence**: Delivers analysis in 5 key sections:
  - Market Landscape Overview
  - Top 4 Competitors Analysis (positioning, strengths, weaknesses, target customers)
  - Whitespace Opportunities (top 3 market gaps)
  - Recommended Differentiation Strategy
  - Key Questions for Product Managers
- **Professional Dashboard**: Clean, intuitive interface with side-by-side competitor cards
- **Export Functionality**: Download complete analysis as a formatted text file
- **Responsive Design**: Professional color scheme optimized for product strategy work

## Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**:

   Create a `.streamlit` directory in the project root:
   ```bash
   mkdir .streamlit
   ```

   Create a `secrets.toml` file inside `.streamlit`:
   ```bash
   touch .streamlit/secrets.toml
   ```

   Add your Anthropic API key to `.streamlit/secrets.toml`:
   ```toml
   ANTHROPIC_API_KEY = "your-api-key-here"
   ```

   **Important**: Never commit the `secrets.toml` file to version control!

## Running the Application

1. **Start the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**:
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL shown in your terminal

3. **Use the dashboard**:
   - Enter a product category (e.g., "CRM Software") or company name (e.g., "Salesforce")
   - Click "Generate Analysis"
   - Review the comprehensive competitive intelligence
   - Download the analysis as a text file for sharing with your team

## Usage Examples

Try analyzing:
- **Product Categories**: "Project Management Tools", "Email Marketing Platforms", "Video Conferencing Software"
- **Companies**: "Slack", "Notion", "Figma", "Shopify"
- **Industries**: "Electric Vehicles", "Food Delivery Services", "Fitness Apps"

## Project Structure

```
pm-insight-engine/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                # This file
└── .streamlit/
    └── secrets.toml         # API key configuration (not in repo)
```

## Customization

### Changing the Claude Model
Edit line 99 in `app.py` to use a different model:
```python
model="claude-opus-4-6"  # For more powerful analysis
```

### Adjusting Analysis Parameters
Modify the prompt in the `generate_analysis()` function to:
- Add more competitors (change from 4 to any number)
- Include additional analysis sections
- Focus on specific aspects of competition

### Styling
Update the CSS in the `st.markdown()` section at the top of `app.py` to customize:
- Colors
- Fonts
- Card layouts
- Spacing

## Troubleshooting

**"Error generating analysis"**
- Verify your API key is correct in `.streamlit/secrets.toml`
- Check your internet connection
- Ensure you have API credits in your Anthropic account

**"Module not found"**
- Run `pip install -r requirements.txt` again
- Make sure you're using Python 3.8+

**App won't start**
- Check if port 8501 is already in use
- Try: `streamlit run app.py --server.port 8502`

## Security Notes

- Keep your `secrets.toml` file private
- Add `.streamlit/secrets.toml` to `.gitignore`
- Never share your API key publicly
- For production deployment, use environment variables or secure secret management

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions:
- Check the [Streamlit documentation](https://docs.streamlit.io/)
- Review [Anthropic API docs](https://docs.anthropic.com/)
- Open an issue in this repository

---

**Built for Product Managers who want to move fast with competitive intelligence.**
