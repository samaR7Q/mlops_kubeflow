@echo off
echo ========================================
echo Testing CI Pipeline Locally
echo ========================================
echo.

echo Stage 1: Environment Setup
echo ---------------------------
python --version
pip --version
echo Installing dependencies...
pip install -r requirements.txt
echo.

echo Stage 2: Pipeline Compilation
echo ------------------------------
echo Compiling components...
python src\pipeline_components.py
if %errorlevel% neq 0 (
    echo ERROR: Component compilation failed!
    exit /b 1
)
echo.

echo Compiling pipeline...
python pipeline.py
if %errorlevel% neq 0 (
    echo ERROR: Pipeline compilation failed!
    exit /b 1
)
echo.

echo Stage 3: Verification
echo ----------------------
echo Checking pipeline.yaml...
if exist pipeline.yaml (
    echo [OK] pipeline.yaml generated successfully
    dir pipeline.yaml
) else (
    echo [FAIL] pipeline.yaml not found!
    exit /b 1
)
echo.

echo Checking component YAMLs...
if exist components\load_data.yaml (
    echo [OK] load_data.yaml exists
) else (
    echo [FAIL] load_data.yaml not found!
    exit /b 1
)

if exist components\preprocess_data.yaml (
    echo [OK] preprocess_data.yaml exists
) else (
    echo [FAIL] preprocess_data.yaml not found!
    exit /b 1
)

if exist components\train_model.yaml (
    echo [OK] train_model.yaml exists
) else (
    echo [FAIL] train_model.yaml not found!
    exit /b 1
)

if exist components\evaluate_model.yaml (
    echo [OK] evaluate_model.yaml exists
) else (
    echo [FAIL] evaluate_model.yaml not found!
    exit /b 1
)

echo.
echo ========================================
echo ALL STAGES PASSED SUCCESSFULLY!
echo ========================================
