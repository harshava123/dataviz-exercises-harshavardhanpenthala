# pages/discounts.py — Diagnose: "How do discounts affect profit?"
# Squiggle: one level DOWN from products — from sub-categories to the order line.
# This page is the KPI band only; the charts come in week 12.
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"

is_discounted = df['discount'].gt(0)
on_discount, at_full = kpis(df[is_discounted]), kpis(df[~is_discounted])
share = on_discount['sales'] / kpis(df)['sales']
# percentage-point gap, same definition as the overview: this group minus the reference
margin_gap = (on_discount['margin'] - at_full['margin']) * 100
loss_lines = int(df['profit'].lt(0).sum())


def tone(change):
    # st.metric colours deltas red/green by default — CVD-safe blue / orange
    return 'blue' if change >= 0 else 'orange'


st.title('How do discounts affect profit?')
st.caption(f'All Superstore orders, {period}. '
           f'A line is discounted when its discount is above zero.')

c1, c2, c3 = st.columns(3)
c1.metric('Share of sales discounted', f'{share:.1%}',
          border=True, height='stretch')
c2.metric('Margin on discounted lines', f"{on_discount['margin']:.1%}",
          f"{margin_gap:+.1f} pts vs full price",
          delta_color=tone(margin_gap), border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,} of {len(df):,}',
          border=True, height='stretch')
