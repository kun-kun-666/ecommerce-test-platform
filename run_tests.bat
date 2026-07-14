@echo off
echo ============================================
echo   电商系统自动化测试平台 - 运行脚本
echo ============================================
echo.

cd /d %~dp0

echo 运行所有测试...
python -m pytest -v --html=reports/report.html --self-contained-html

echo.
echo 测试完成！报告已保存到 reports/report.html
echo.
pause