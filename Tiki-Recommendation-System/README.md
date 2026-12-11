# Tiki — Personalized Product Recommendation System

## Project overview

**Project:** Optimize the product recommendation system to improve personalization for Tiki  
**Course:** Business Data Analytics Project (PTDLKD)  
**Institution:** Hanoi University of Industry (HaUI)  
**Period:** April–June 2026  
**Project type:** Academic team project

This project proposes a data-driven recommendation system for Tiki. The business objective is to help customers discover relevant products more easily while supporting higher engagement, add-to-cart activity, and purchase conversion.

The project is framed around Tiki as the target e-commerce platform. The review and product metadata used for experimentation are public e-commerce datasets; they should not be interpreted as Tiki's internal customer data.

## Business problem

As product catalogs grow, customers may spend more time searching for suitable items. Popularity-based or fixed-rule recommendations may not reflect each customer's preferences and interaction history.

The proposed solution combines user behavior and product attributes to generate personalized Top-N product recommendations.

## Data and preparation

The project considers two main data groups:

- **User review data:** user and product identifiers, rating, review text and summary, verified-purchase status, helpful votes, and review timestamps.
- **Product metadata:** product title, description, features, technical attributes, brand, category, price, image, and product relationships such as also-buy, also-viewed, and similar.

The proposed ETL process covers data extraction, cleaning, standardization, integration, and preparation for model training. The report also designs a warehouse structure with dimension tables such as `DimUser`, `DimProduct`, `DimCategory`, and `DimBrand`, together with fact tables such as `FactReview` and `FactRecommendation`.

## Recommendation approach

The project follows a **Hybrid Recommendation System** approach:

1. **Collaborative Filtering (CF):** uses historical user–product interactions to identify preference patterns. The practical work includes an SVD-based collaborative-filtering approach.
2. **Content-Based Filtering (CBF):** uses product attributes and descriptions to identify items with similar characteristics.
3. **Hybrid approach:** combines collaborative and content-based signals to make recommendations more robust, including when interaction history is limited (the Cold Start problem).

The intended system output is a personalized Top-N product list for each user, which could be delivered through a Recommendation API to a website or mobile application.

## My contribution

According to the team's task-allocation record, my role was **Technical Member**. My assigned responsibilities were:

- Building and processing input data for the recommendation models.
- Developing Collaborative Filtering and Content-Based Filtering components.
- Combining the components into a Hybrid Recommendation System.
- Supporting the review of model outputs and recommendation results.

The team's progress report records these technical tasks as completed.

## Business evaluation and implementation plan

The report proposes an Agile/Scrum implementation plan and a hybrid infrastructure combining a data warehouse and cloud services.

Business performance is intended to be assessed using:
- Click-through rate (CTR) on recommended products.
- Purchase conversion rate from recommended products.
- Add-to-cart rate from recommended products.

The financial section evaluates project feasibility using ROI, IRR, and NPV. These are project estimates and proposed evaluation measures, not verified outcomes from a live Tiki deployment.

## Tools and technologies

Python, Pandas, Scikit-learn, Scikit-surprise, Excel, ETL concepts, data warehousing, Collaborative Filtering, Content-Based Filtering, and Hybrid Recommendation Systems.

## Project materials

The source-code and data folder supplied for the project is available here:

[Open project code and data folder on Google Drive](https://drive.google.com/drive/folders/1X-ZlPX_MRTs9CTDfMBUkx7k0LaAsQubd?usp=sharing)

The full academic report and supporting financial and team-planning documents are maintained separately from this repository.

## Notes

This is an academic project and a proposed business solution. The report describes the intended architecture, KPIs, and financial evaluation; it does not claim that the system was deployed in Tiki's production environment.
