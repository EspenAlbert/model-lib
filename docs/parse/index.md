<!-- === DO_NOT_EDIT: pkg-ext header === -->
# parse

<!-- === OK_EDIT: pkg-ext header === -->

<!-- === DO_NOT_EDIT: pkg-ext symbols === -->
- [`FrontmatterSplit`](#frontmattersplit_def)
- [`parse_dict`](#parse_dict_def)
- [`parse_frontmatter`](#parse_frontmatter_def)
- [`parse_list`](#parse_list_def)
- [`parse_model`](#parse_model_def)
- [`parse_payload`](#parse_payload_def)
- [`split_frontmatter`](#split_frontmatter_def)
<!-- === OK_EDIT: pkg-ext symbols === -->

<!-- === DO_NOT_EDIT: pkg-ext symbol_details_header === -->
## Symbol Details
<!-- === OK_EDIT: pkg-ext symbol_details_header === -->

<!-- === DO_NOT_EDIT: pkg-ext parse_dict_def === -->
<a id="parse_dict_def"></a>

### function: `parse_dict`
- [source](../../model_lib/serialize/parse.py#L190)
> **Since:** 0.100.0

```python
def parse_dict(
    payload: ~RegisteredPayloadT | str | bytes | Path | dict | list, format: FileFormat | str = "json"
) -> dict: ...
```

### Changes

| Version | Change |
|---------|--------|
| 0.100.0 | Made public |
<!-- === OK_EDIT: pkg-ext parse_dict_def === -->
<!-- === DO_NOT_EDIT: pkg-ext parse_list_def === -->
<a id="parse_list_def"></a>

### function: `parse_list`
- [source](../../model_lib/serialize/parse.py#L183)
> **Since:** 0.100.0

```python
def parse_list(
    payload: ~RegisteredPayloadT | str | bytes | Path | dict | list, format: FileFormat | str = "json"
) -> list: ...
```

### Changes

| Version | Change |
|---------|--------|
| 0.100.0 | Made public |
<!-- === OK_EDIT: pkg-ext parse_list_def === -->
<!-- === DO_NOT_EDIT: pkg-ext parse_model_def === -->
<a id="parse_model_def"></a>

### function: `parse_model`
- [source](../../model_lib/serialize/parse.py#L55)
> **Since:** 0.100.0

```python
def parse_model(
    payload: ~RegisteredPayloadT | str | bytes | Path | dict | list,
    t: type[~T] | None = None,
    format: FileFormat | str = "json",
    extra_kwargs: Mapping[str, Any] | None = None,
) -> ~T: ...
```

### Changes

| Version | Change |
|---------|--------|
| 0.100.0 | Made public |
<!-- === OK_EDIT: pkg-ext parse_model_def === -->
<!-- === DO_NOT_EDIT: pkg-ext parse_payload_def === -->
<a id="parse_payload_def"></a>

### function: `parse_payload`
- [source](../../model_lib/serialize/parse.py#L197)
> **Since:** 0.100.0

```python
def parse_payload(payload: object, format="json") -> dict | list: ...
```

### Changes

| Version | Change |
|---------|--------|
| 0.100.0 | Made public |
<!-- === OK_EDIT: pkg-ext parse_payload_def === -->
<!-- === DO_NOT_EDIT: pkg-ext frontmattersplit_def === -->
<a id="frontmattersplit_def"></a>

### class: `FrontmatterSplit`
- [source](../../model_lib/serialize/frontmatter.py#L15)
> **Since:** unreleased

```python
class FrontmatterSplit(tuple): ...
```

FrontmatterSplit(frontmatter, body)

### Changes

| Version | Change |
|---------|--------|
| unreleased | Made public |
<!-- === OK_EDIT: pkg-ext frontmattersplit_def === -->
<!-- === DO_NOT_EDIT: pkg-ext parse_frontmatter_def === -->
<a id="parse_frontmatter_def"></a>

### function: `parse_frontmatter`
- [source](../../model_lib/serialize/frontmatter.py#L30)
> **Since:** unreleased

```python
def parse_frontmatter(text: str, t: type[~T]) -> ~T | None: ...
```

The block parsed as `t`; None without a block. Invalid YAML or a failed validation raises.

### Changes

| Version | Change |
|---------|--------|
| unreleased | Made public |
<!-- === OK_EDIT: pkg-ext parse_frontmatter_def === -->
<!-- === DO_NOT_EDIT: pkg-ext split_frontmatter_def === -->
<a id="split_frontmatter_def"></a>

### function: `split_frontmatter`
- [source](../../model_lib/serialize/frontmatter.py#L20)
> **Since:** unreleased

```python
def split_frontmatter(text: str) -> FrontmatterSplit: ...
```

The YAML block and the body after it, without the body's leading blank lines.

A text without a complete block comes back unchanged as the body.

### Changes

| Version | Change |
|---------|--------|
| unreleased | Made public |
<!-- === OK_EDIT: pkg-ext split_frontmatter_def === -->