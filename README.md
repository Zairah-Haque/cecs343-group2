# Tea Shop 

- The Tea Shop is an online shopping platform for consumers to order tea from online. They can browse through a selection of teas that are offered, then select the tea they like, and purchase the item. It is later shipped to their door. This is created for people who are too busy to pick their drink in person.

## Team:
Zairah - Zairah-Haque - Coordinator
Sangthian - Santie0 - QA lead
Ivan - Ivanluu005 - UX Lead 
Kekoa - kekoavan - DevOps and CI owner 
Michael - Biltzeebub - Documentation and Log lead

## Planned Features: 
 - Tea catalogue
 - Payment method
 - Delivery method

## Running

Requires Python 3.12. From the repository root:

```
pip install -r requirements.txt
cd tea-catalog-code
flask --app app run
```

Open http://127.0.0.1:5000/ (in a Codespace, open the forwarded port 5000).

## Testing

From the repository root:

```
pytest
```


## Licensing:
This project is licensed under the Apache License 2.0. See the [LICENSE](LICENSE) file.

Dependencies keep their own licences: Flask is BSD-3-Clause and pytest is MIT.

## CI

[![CI](https://github.com/Zairah-Haque/cecs343-group2/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Zairah-Haque/cecs343-group2/actions/workflows/ci.yml)

## Coverage

Total coverage: 91% (CI run #204 on main, commit 447ae8e, 2026-12-06). Command: `pytest --cov=. --cov-report=term`

The total includes the test files. App code alone (`tea-catalog-code/app.py`): 97%.

##  Verification debt

Weighted count: 7 (computed 2026-11-06)
