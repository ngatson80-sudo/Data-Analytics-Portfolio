# Tiki — Personalized Product Recommendation System

> **Business Data Analytics Project (PTDLKD) | Hanoi University of Industry (HaUI) | April–June 2026**

An academic team project proposing a personalized product recommendation solution for Tiki. The project combines customer review analysis, product metadata, machine learning, data warehouse design, and financial feasibility analysis to support more relevant product discovery.

**Important data note:** Tiki is the target business context. The experiments use the public **Amazon Review Data 2018** dataset as a proxy; the data is not Tiki's internal customer or transaction data.

---

## 1. Business Problem

In an e-commerce platform with a large product catalog, customers may find it difficult to discover products that match their interests. Recommendations based only on popularity or fixed rules may not adequately reflect individual preferences.

This project proposes a hybrid recommendation approach that uses both:

- **Customer behaviour:** ratings and user–product interactions.
- **Product characteristics:** title, brand, category, description, features, price and rating-related attributes.

The intended outcome is a personalized **Top-N** list that can help customers discover relevant products and support business goals such as engagement, add-to-cart activity and purchase conversion.

## 2. Project Objectives

- Explore customer review and product metadata.
- Prepare and integrate data for recommendation modelling.
- Build Content-Based Filtering and Collaborative Filtering components.
- Combine both approaches into a Hybrid Recommendation System.
- Generate personalized Top-N recommendations for a customer.
- Design a supporting ETL and data warehouse architecture.
- Define business KPIs and assess the proposal's financial feasibility.

## 3. Dataset

**Source:** Amazon Review Data 2018 — Jianmo Ni, University of California San Diego (UCSD).

The notebook focuses on three product categories:

| Category | Description |
|---|---|
| Cell Phones & Accessories | Mobile phones and accessories |
| Electronics | Electronic products |
| Video Games | Gaming products |

The notebook limits the review data loaded per category to manage memory usage, selects the most frequently reviewed products, and matches reviews with product metadata.

### Data preprocessing

1. Select the top 5,000 most frequently reviewed products.
2. Aggregate duplicate user–product ratings using the mean.
3. Apply **5-core filtering** (users and products must each have at least five ratings).
4. Keep products available in both review data and metadata.
5. Clean and prepare product attributes for feature engineering.

## 4. Project Workflow

```mermaid
flowchart TD
    A[Amazon Review Data 2018] --> B[Data Collection]
    B --> C[Data Cleaning and Preprocessing]
    C --> D[Exploratory Data Analysis]
    D --> E[Feature Engineering]
    E --> F[Content-Based Filtering]
    E --> G[Collaborative Filtering]
    G --> H[RMSE and MAE Evaluation]
    H --> I[Best CF Model Selection]
    F --> J[Hybrid Recommendation]
    I --> J
    J --> K[Personalized Top-N]
    K --> L[Ranking Evaluation and Model Comparison]
```

## 5. Recommendation Methods

### 5.1 Content-Based Filtering (CBF)

Product information is transformed into text features and vectorized using **TF-IDF**. The notebook builds a customer profile from products the customer has rated, then uses **Cosine Similarity** to find similar products.

Features used in the combined product representation include:

- Product title and brand (weighted more heavily).
- Sub-category.
- Product description and features.
- Price segment.
- Rating segment.

To reduce memory usage, the notebook uses a sparse TF-IDF matrix and calculates similarity between a customer profile and the product matrix rather than building a full product-to-product similarity matrix.

### 5.2 Collaborative Filtering (CF)

Collaborative Filtering learns patterns from historical user–product ratings. The notebook compares the following algorithms:

| Algorithm | Description |
|---|---|
| NormalPredictor | Baseline prediction using the rating distribution |
| BaselineOnly | Baseline estimates with user/item biases |
| KNNBasic | User-based nearest-neighbour recommendation |
| KNNBaseline | Neighbour-based recommendation with baseline estimates |
| SVD | Matrix factorization using latent factors |

The models are evaluated using **5-fold cross-validation** with RMSE and MAE. SVD is then trained for use in the hybrid recommendation component.

### 5.3 Hybrid Recommendation

The final approach combines the CBF and SVD signals:

```text
Hybrid Score = α × CBF Rank + (1 − α) × SVD Rank
```

The notebook converts the two component scores into percentile ranks before combining them. It also includes an adaptive alpha setting based on the number of products in a customer's interaction history:

| Number of interacted products | α |
|---|---:|
| Fewer than 5 | 0.7 |
| From 5 to fewer than 20 | 0.5 |
| 20 or more | 0.4 |

This design gives more weight to product content when interaction history is limited, while allowing collaborative signals to contribute more as history grows.

## 6. Model Evaluation

The notebook includes two types of evaluation:

- **Rating prediction:** 5-fold cross-validation and a 20% holdout test using RMSE and MAE.
- **Top-N ranking:** a Leave-One-Out evaluation comparing CBF, SVD and Hybrid using Precision@10, Recall@10, F1@10 and NDCG@10 on a sample of users.

The ranking evaluation is included as an experimental component. Its data-splitting and metric implementation should be reviewed further before treating the resulting scores as reliable, generalizable performance estimates. No production or live-Tiki performance is claimed.

## 7. Final Recommendation Output

The notebook's final recommendation function:

- Accepts a customer ID and the requested number of recommendations.
- Checks whether the customer exists in the available data.
- Displays the customer's interaction history.
- Generates personalized Top-N products using the Hybrid approach.
- Returns product information and recommendation scores.
- Can compare CBF, SVD and Hybrid recommendations for the same customer.

## 8. Data Warehouse and ETL Design

The project report proposes a data warehouse to organize customer, product and recommendation information. The design includes dimension and fact tables such as:

- `DimUser`
- `DimProduct`
- `DimCategory`
- `DimBrand`
- `FactReview`
- `FactRecommendation`

The proposed ETL flow covers extraction, cleaning, transformation, integration and storage of review and product metadata.

## 9. Business Evaluation

The report proposes the following KPIs for evaluating the solution if implemented:

| KPI | Purpose |
|---|---|
| Click-Through Rate (CTR) | Measure engagement with recommended products |
| Conversion Rate | Measure purchases resulting from recommendations |
| Add-to-Cart Rate | Measure purchase intent after recommendation exposure |

These are proposed business measures, not observed results from a live Tiki system.

## 10. Financial Feasibility

An accompanying Excel model evaluates the proposed project using financial indicators including:

- Return on Investment (ROI)
- Internal Rate of Return (IRR)
- Net Present Value (NPV)

The figures in the workbook are scenario-based estimates derived from projected revenue, investment and operating costs. They should not be interpreted as realized financial results.

## 11. My Contribution

**Role: Technical Member**

According to the team's task allocation, my responsibilities included:

- Preparing and processing input data for the recommendation models.
- Developing the Collaborative Filtering and Content-Based Filtering components.
- Combining the two components into a Hybrid Recommendation System.
- Reviewing model outputs and recommendation results.

## 12. Tools and Technologies

| Area | Tools / Methods |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| Machine learning | Scikit-learn, Scikit-surprise |
| Text representation | TF-IDF |
| Similarity | Cosine Similarity |
| Recommendation | CBF, Collaborative Filtering, SVD, Hybrid |
| Evaluation | RMSE, MAE, Precision@K, Recall@K, F1@K, NDCG@K |
| Data architecture | ETL, Data Warehouse |
| Financial analysis | Microsoft Excel |
| Development environment | Google Colab |

## 13. Repository Contents

| File | Description |
|---|---|
| [RCM SYSTEM V5 (2).json](./RCM%20SYSTEM%20V5%20(2).json) | Main recommendation notebook, including code, analysis and experimental outputs |
| [2.BangtinhROI_hoanchinh.xlsx](./2.BangtinhROI_hoanchinh.xlsx) | Financial feasibility and investment analysis |
| [Project code and data folder](https://drive.google.com/drive/folders/1X-ZlPX_MRTs9CTDfMBUkx7k0LaAsQubd?usp=sharing) | Shared project code and data resources |

The full academic report and team planning documents are maintained separately from this repository.

## 14. How to Run

1. Open the notebook file in this repository.
2. If needed, rename its `.json` extension to `.ipynb` so it can be opened as a Jupyter notebook.
3. Open it in Google Colab or Jupyter Notebook.
4. Install the required packages:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scikit-surprise
```

5. Obtain the required Amazon Review Data 2018 review and metadata files.
6. Update the dataset paths in the data-loading cells to match your environment.
7. Run the notebook cells in order.

Dataset access and download steps may need to be configured according to the source files available to you.

## 15. Future Improvements

- Validate the ranking evaluation with a leakage-free train/test design.
- Tune the hybrid weighting strategy using validation data.
- Improve cold-start handling for new users and products.
- Add more robust ranking and diversity metrics.
- Integrate real-time interaction data.
- Develop a Recommendation API and test it with a front-end application.
- Conduct A/B testing using actual business data before evaluating business impact.

---

## Disclaimer

This is an academic project developed for learning and portfolio purposes. Tiki is used as the target business context; the project is not an official Tiki engagement and has not been deployed in Tiki's production environment. Dataset experiments and financial projections should not be represented as actual Tiki business results.
