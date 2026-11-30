
  
  create view "northwind_dw"."main_staging"."stg_suppliers__dbt_tmp" as (
    select
    id          as supplier_id,
    company     as supplier_company,
    city,
    state_province,
    country_region
from "northwind_dw"."raw"."suppliers"
  );
