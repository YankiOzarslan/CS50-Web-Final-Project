select season, count(*)
from episodes
where topic is not null
group by season;
