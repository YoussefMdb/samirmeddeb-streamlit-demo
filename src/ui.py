from __future__ import annotations

import streamlit as st
from typing import List, Dict, Any


def load_css(path: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def hero(kicker: str, title: str, subtitle: str, rtl: bool = False) -> None:
    cls = "hero rtl" if rtl else "hero"
    st.markdown(
        f"""
        <div class="{cls}">
          <div class="hero-kicker">{kicker}</div>
          <div class="hero-title">{title}</div>
          <div class="hero-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def chips(values: List[str]) -> str:
    if not values:
        return ""
    html = '<div class="chips">' + "".join([f'<span class="chip">{v}</span>' for v in values]) + "</div>"
    return html


def content_card(item: Dict[str, Any]) -> None:
    meta = " • ".join([x for x in [item.get("kind"), item.get("author"), item.get("date"), item.get("domain")] if x])
    st.markdown(
        f"""
        <div class="card">
          <div class="card-title">{item.get("title","")}</div>
          <div class="card-meta">{meta}</div>
          <div class="card-body">{item.get("summary","")}</div>
          {chips(item.get("keywords", []))}
        </div>
        """,
        unsafe_allow_html=True,
    )


def ad_box(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="adbox">
          <div style="font-weight:700; margin-bottom:6px;">{title}</div>
          <div style="opacity:0.92; line-height:1.45;">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
