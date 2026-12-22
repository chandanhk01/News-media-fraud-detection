@echo off
REM Customize values and ensure Sqoop, Hadoop and MySQL Connector/J are configured.
set MYSQL_HOST=localhost
set MYSQL_DB=news_fraud
set MYSQL_USER=root
set MYSQL_TABLE=news_articles
sqoop import --connect jdbc:mysql://%MYSQL_HOST%:3306/%MYSQL_DB% --username %MYSQL_USER% --table %MYSQL_TABLE% --target-dir /news_media_fraud/mysql_import --as-parquetfile --compression-codec org.apache.hadoop.io.compress.SnappyCodec --num-mappers 1
