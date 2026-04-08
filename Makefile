clean:
	@find -type d -iname "__pycache__" | xargs rm -rf
	@find -type d -iname ".mypy_cache" | xargs rm -rf
