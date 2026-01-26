@echo off
set curdir=%cd%
pushd %~dp0
if "%*"=="" (echo input nothing ) else (
@python startor.py %curdir% %*
)
pushd %curdir%
echo on
