SELECT B.CATEGORY, sum(S.sales) as TOTAL_SALES
from BOOK B
inner join
BOOK_SALES S
on B.BOOK_ID = S.BOOK_ID
where YEAR(S.SALES_DATE) = '2022' and MONTH(S.SALES_DATE) = '01'
group by B.category
order by CATEGORY;