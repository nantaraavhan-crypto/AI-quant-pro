# AI Quant Pro Deployment

## Run locally
streamlit run app/dashboard/dashboard.py

## Required .env
APP_PASSWORD=admin123
BROKER_MODE=PAPER
UPSTOX_ACCESS_TOKEN=

## Recommended deployment
- Streamlit Community Cloud for demo
- Render / Railway / VPS for persistent deployment
- Use Supabase/Firebase for real auth later

## Safety
Keep BROKER_MODE=PAPER unless broker integration is fully tested.