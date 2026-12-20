# TW Sales Flow — Odoo 19 Community 銷售預測/訂單/銷貨整合模組

依《Odoo銷售流程_系統分析文件》實作。模組名稱 `tw_sales_flow`,相依:`sale_management`、`sale_stock`、`stock`、`account`(皆為 Community 內建)。

## 1. 內容總覽

```
odoo-docker/
├─ addons/tw_sales_flow/      Odoo 模組(程式碼)
│  ├─ models/                 partner、客戶品號、預測、目標、促銷、訂單/出貨擴充、報表
│  ├─ views/ security/ data/  畫面、權限、序號與促銷折讓商品
│  └─ tests/test_flow.py      自動化測試(9 項)
├─ docker-compose.yml         本機/主機共用的容器設定
├─ config/odoo.conf           Odoo 設定檔
├─ deploy/nginx-odoo.conf     反向代理 + HTTPS 範本
├─ deploy/backup.sh           備份腳本
└─ .env.example               資料庫密碼範本
```

### 與分析文件的對應
| 分析文件章節 | 實作 |
|---|---|
| 信用控制(五時點、五比率、三態) | `res.config.settings` 公司預設 + 客戶頁籤覆寫;`partner.tw_credit_check`;訂單存檔/確認、出貨驗證、暫出驗證查核 |