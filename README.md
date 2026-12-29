Last updated: 2026-12-04

# مكتبة influxdb للغة APL

مكتبة influxdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `influxdb`.

## التثبيت

```
عمار مكتبة تحميل influxdb
```

أو من داخل مشروعك:

```apl
استورد influxdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `influxdb`، فلازم تكون متسطبة:

```
pip install influxdb
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 95، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفلوكسدب_ريسولتسيت_نتيجة_ضبط` | `influxdb.resultset.ResultSet` | دالة |
| `ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_بوينت_فروم_كولس_فالس` | `influxdb.resultset.ResultSet.point_from_cols_vals` | دالة |
| `ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_جلب_بوينتس` | `influxdb.resultset.ResultSet.get_points` | دالة |
| `ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_عناصر` | `influxdb.resultset.ResultSet.items` | دالة |
| `ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_مفاتيح` | `influxdb.resultset.ResultSet.keys` | دالة |
| `ينفلوكسدب_سطر_بروتوكول_كوت_ليتيرال` | `influxdb.line_protocol.quote_literal` | دالة |
| `ينفلوكسدب_سطر_بروتوكول_كوت_يدينت` | `influxdb.line_protocol.quote_ident` | دالة |
| `ينفلوكسدب_سطر_بروتوكول_ماك_أسطر` | `influxdb.line_protocol.make_lines` | دالة |
| `ينفلوكسدب_سطر_بروتوكول_ماك_سطر` | `influxdb.line_protocol.make_line` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت` | `influxdb.client.InfluxDBClient` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_داتاباس` | `influxdb.client.InfluxDBClient.drop_database` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_ريتينتيون_بوليسي` | `influxdb.client.InfluxDBClient.drop_retention_policy` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_كونتينواوس_كويري` | `influxdb.client.InfluxDBClient.drop_continuous_query` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_ميسوريمينت` | `influxdb.client.InfluxDBClient.drop_measurement` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_وسير` | `influxdb.client.InfluxDBClient.drop_user` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أغلق` | `influxdb.client.InfluxDBClient.close` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_داتاباس` | `influxdb.client.InfluxDBClient.create_database` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_ريتينتيون_بوليسي` | `influxdb.client.InfluxDBClient.create_retention_policy` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_كونتينواوس_كويري` | `influxdb.client.InfluxDBClient.create_continuous_query` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_وسير` | `influxdb.client.InfluxDBClient.create_user` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_احذف_سيريس` | `influxdb.client.InfluxDBClient.delete_series` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_اكتب` | `influxdb.client.InfluxDBClient.write` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس` | `influxdb.client.InfluxDBClient.write_points` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_التير_ريتينتيون_بوليسي` | `influxdb.client.InfluxDBClient.alter_retention_policy` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_بينج` | `influxdb.client.InfluxDBClient.ping` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جرانت_ادمين_بريفيليجيس` | `influxdb.client.InfluxDBClient.grant_admin_privileges` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جرانت_بريفيليج` | `influxdb.client.InfluxDBClient.grant_privilege` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_بريفيليجيس` | `influxdb.client.InfluxDBClient.get_list_privileges` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس` | `influxdb.client.InfluxDBClient.get_list_database` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ريتينتيون_بوليسيس` | `influxdb.client.InfluxDBClient.get_list_retention_policies` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_سيريس` | `influxdb.client.InfluxDBClient.get_list_series` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كونتينواوس_كويريس` | `influxdb.client.InfluxDBClient.get_list_continuous_queries` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ميسوريمينتس` | `influxdb.client.InfluxDBClient.get_list_measurements` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_وسيرس` | `influxdb.client.InfluxDBClient.get_list_users` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريفوك_ادمين_بريفيليجيس` | `influxdb.client.InfluxDBClient.revoke_admin_privileges` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريفوك_بريفيليج` | `influxdb.client.InfluxDBClient.revoke_privilege` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريكويست` | `influxdb.client.InfluxDBClient.request` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سويتش_داتاباس` | `influxdb.client.InfluxDBClient.switch_database` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سويتش_وسير` | `influxdb.client.InfluxDBClient.switch_user` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سيند_باكيت` | `influxdb.client.InfluxDBClient.send_packet` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ضبط_وسير_باسورد` | `influxdb.client.InfluxDBClient.set_user_password` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_فروم_دسن` | `influxdb.client.InfluxDBClient.from_dsn` | دالة |
| `ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_كويري` | `influxdb.client.InfluxDBClient.query` | دالة |
| `ينفلوكسدب_مقطّع_جسون_لودس` | `influxdb.chunked_json.loads` | دالة |
| `ينفلوكسدب_هيلبير_سيريس_هيلبير` | `influxdb.helper.SeriesHelper` | دالة |
| `ينفلوكسدب_هيلبير_سيريس_هيلبير_كوميت` | `influxdb.helper.SeriesHelper.commit` | دالة |
| `ينفلوكسدب_يكسيبتيونس_ينفلوكس_DB_سيرفير_خطأ` | `influxdb.exceptions.InfluxDBServerError` | دالة |
| `ينفلوكسدب_يكسيبتيونس_ينفلوكس_DB_كلينت_خطأ` | `influxdb.exceptions.InfluxDBClientError` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت` | `influxdb.influxdb08.dataframe_client.DataFrameClient` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_اكتب_بوينتس` | `influxdb.influxdb08.dataframe_client.DataFrameClient.write_points` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_اكتب_بوينتس_ويث_بريسيسيون` | `influxdb.influxdb08.dataframe_client.DataFrameClient.write_points_with_precision` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_كويري` | `influxdb.influxdb08.dataframe_client.DataFrameClient.query` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت` | `influxdb.influxdb08.client.InfluxDBClient` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_داتاباس_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.add_database_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_داتاباس_وسير` | `influxdb.influxdb08.client.InfluxDBClient.add_database_user` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_كلوستير_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.add_cluster_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_إنشاء_داتاباس` | `influxdb.influxdb08.client.InfluxDBClient.create_database` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_إنشاء_ستشيدوليد_احذف` | `influxdb.influxdb08.client.InfluxDBClient.create_scheduled_delete` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_بوينتس` | `influxdb.influxdb08.client.InfluxDBClient.delete_points` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس` | `influxdb.influxdb08.client.InfluxDBClient.delete_database` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.delete_database_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس_وسير` | `influxdb.influxdb08.client.InfluxDBClient.delete_database_user` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_ستشيدوليد_احذف` | `influxdb.influxdb08.client.InfluxDBClient.remove_scheduled_delete` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_سيريس` | `influxdb.influxdb08.client.InfluxDBClient.delete_series` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_كلوستير_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.delete_cluster_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب` | `influxdb.influxdb08.client.InfluxDBClient.write` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس` | `influxdb.influxdb08.client.InfluxDBClient.write_points` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس_ويث_بريسيسيون` | `influxdb.influxdb08.client.InfluxDBClient.write_points_with_precision` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_التير_داتاباس_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.alter_database_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_التير_داتاباس_وسير` | `influxdb.influxdb08.client.InfluxDBClient.alter_database_user` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_داتاباس_قائمة` | `influxdb.influxdb08.client.InfluxDBClient.get_database_list` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_داتاباس_وسيرس` | `influxdb.influxdb08.client.InfluxDBClient.get_database_users` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس` | `influxdb.influxdb08.client.InfluxDBClient.get_list_database` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس_ادمينس` | `influxdb.influxdb08.client.InfluxDBClient.get_list_database_admins` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ستشيدوليد_احذف` | `influxdb.influxdb08.client.InfluxDBClient.get_list_scheduled_delete` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_سيريس` | `influxdb.influxdb08.client.InfluxDBClient.get_list_series` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كلوستير_ادمينس` | `influxdb.influxdb08.client.InfluxDBClient.get_list_cluster_admins` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كونتينواوس_كويريس` | `influxdb.influxdb08.client.InfluxDBClient.get_list_continuous_queries` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_بيرميسيون` | `influxdb.influxdb08.client.InfluxDBClient.update_permission` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_داتاباس_ادمين_باسورد` | `influxdb.influxdb08.client.InfluxDBClient.update_database_admin_password` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_داتاباس_وسير_باسورد` | `influxdb.influxdb08.client.InfluxDBClient.update_database_user_password` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_كلوستير_ادمين_باسورد` | `influxdb.influxdb08.client.InfluxDBClient.update_cluster_admin_password` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_خطأ` | `influxdb.influxdb08.client.InfluxDBClientError` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ريكويست` | `influxdb.influxdb08.client.InfluxDBClient.request` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_داتاباس` | `influxdb.influxdb08.client.InfluxDBClient.switch_database` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_دب` | `influxdb.influxdb08.client.InfluxDBClient.switch_db` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_وسير` | `influxdb.influxdb08.client.InfluxDBClient.switch_user` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سيند_باكيت` | `influxdb.influxdb08.client.InfluxDBClient.send_packet` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ضبط_داتاباس_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.set_database_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_فروم_دسن` | `influxdb.influxdb08.client.InfluxDBClient.from_dsn` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_كويري` | `influxdb.influxdb08.client.InfluxDBClient.query` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ونسيت_داتاباس_ادمين` | `influxdb.influxdb08.client.InfluxDBClient.unset_database_admin` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_مقطّع_جسون_لودس` | `influxdb.influxdb08.chunked_json.loads` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_هيلبير_سيريس_هيلبير` | `influxdb.influxdb08.helper.SeriesHelper` | دالة |
| `ينفلوكسدب_ينفلوكسدب_08_هيلبير_سيريس_هيلبير_كوميت` | `influxdb.influxdb08.helper.SeriesHelper.commit` | دالة |
| `ينفلوكسدب_سطر_بروتوكول_PY2` | `influxdb.line_protocol.PY2` | ثابت |
