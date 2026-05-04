def get_theme(mode):

    if mode == "dark":
        theme = {
            "bg": "#0E1117",
            "secondary_bg": "#1E1E2E",
            "text": "#FFFFFF",
            "primary": "#6C63FF",
            "hover": "#5548E0",
            "border": "#2E2E3E",
        }
    else:
        theme = {
            "bg": "#F5F7FA",
            "secondary_bg": "#FFFFFF",
            "text": "#1A1A2E",
            "primary": "#6C63FF",
            "hover": "#5548E0",
            "border": "#E0E0E0",
        }

    return theme


def apply_theme(theme):
    return f"""
    <style>
    .stApp {{
        background-color: {theme['bg']};
    }}
    [data-testid="stSidebar"] {{
        background-color: {theme['secondary_bg']};
        border-right: 1px solid {theme['border']};
    }}
    html, body, [class*="css"] {{
        color: {theme['text']};
    }}
    .stButton > button {{
        background-color: {theme['primary']};
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 20px;
        font-weight: 600;
        transition: 0.3s;
    }}
    .stButton > button:hover {{
        background-color: {theme['hover']};
        color: white;
        transform: scale(1.02);
    }}
    [data-testid="stMetric"] {{
        background-color: {theme['secondary_bg']};
        border-radius: 12px;
        padding: 20px;
        border: 1px solid {theme['border']};
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }}
    [data-testid="stMetricValue"] {{
        color: {theme['primary']};
        font-size: 2rem;
        font-weight: 700;
    }}
    [data-testid="stMetricLabel"] {{
        color: {theme['text']};
        font-weight: 500;
    }}
    h1 {{
        color: {theme['primary']};
        font-weight: 700;
    }}
    h2, h3 {{
        color: {theme['text']};
        font-weight: 600;
    }}
    hr {{
        border-color: {theme['border']};
    }}
    .stTextInput > div > div > input {{
        background-color: {theme['secondary_bg']};
        color: {theme['text']};
        border: 1px solid {theme['border']};
        border-radius: 8px;
    }}
    .stSelectbox > div > div {{
        background-color: {theme['secondary_bg']};
        color: {theme['text']};
        border: 1px solid {theme['border']};
        border-radius: 8px;
    }}
    [data-testid="stForm"] {{
        background-color: {theme['secondary_bg']};
        border-radius: 12px;
        padding: 20px;
        border: 1px solid {theme['border']};
    }}

    /* Fix light mode text visibility */
    p, span, label, div, h1, h2, h3, h4 {{
    color: {theme['text']} !important;
    }}

  /* Fix selectbox text */
    .stSelectbox div[data-baseweb="select"] span {{
    color: {theme['text']} !important;
    }}

  /* Fix metric text */
    [data-testid="stMetricValue"] {{
    color: {theme['primary']} !important;
    }}

    /* Hide sidebar collapse button */
    [data-testid="collapsedControl"] {{
    display: none !important;
    }}

    button[kind="header"] {{
    display: none !important;
    }}

     /* Tab buttons */
    button[data-baseweb="tab"] {{
    background-color: {theme['secondary_bg']} !important;
    border-radius: 8px !important;
    border: 1px solid {theme['border']} !important;
    padding: 8px 20px !important;
    margin-right: 8px !important;
    color: {theme['text']} !important;
    font-weight: 500 !important;
    }}

   /* Active tab */
    button[data-baseweb="tab"][aria-selected="true"] {{
    background-color: {theme['primary']} !important;
    color: white !important;
    border-color: {theme['primary']} !important;
  }}

  /* Hide underline */
  div[data-baseweb="tab-highlight"] {{
    display: none !important;
  }}

  /* Tab list container */
  div[data-baseweb="tab-list"] {{
    background-color: transparent !important;
    gap: 8px !important;
  }}
  </style>
  """