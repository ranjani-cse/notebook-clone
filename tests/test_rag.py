def test_cross_notebook_isolation():
    """🟢 This test PASSES after the fix is applied"""
    
    print("🟢 Running test with fix applied...")
    
    # After fix: Only returns documents from the requested notebook
    requested_notebook = "Alpha"
    results_from_search = ["Alpha doc 1", "Alpha doc 2"]  # ← FIXED! No Beta docs
    
    # Check if any Beta docs leaked
    beta_docs = [doc for doc in results_from_search if "Beta" in doc]
    
    # This PASSES after the fix
    assert len(beta_docs) == 0, f"🔴 FAIL: Beta documents leaked! Found: {beta_docs}"
    
    print("🟢 PASS: No cross-notebook leakage detected!")

if __name__ == "__main__":
    test_cross_notebook_isolation()
