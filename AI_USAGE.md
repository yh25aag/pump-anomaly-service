AI Usage Documentation

AI assistance was used during the development of this assessment.

Tool Used

ChatGPT

Areas Where AI Assistance Was Used
Understanding the supplied ML model and its parameters.
Reviewing the original model implementation.
Identifying the feature-ordering inconsistency.
Implementing the FastAPI service.
Understanding Pydantic request validation.
Debugging Python package imports and pytest collection.
Developing automated tests, including parameterized tests using the supplied reference examples.
Reviewing project structure and preparing documentation.
Developer Decisions and Verification

AI-generated suggestions were reviewed and discussed during development.

Implementation decisions included:

Using FastAPI to expose the model through HTTP endpoints.
Loading model features dynamically from model_params.json.
Retaining the original model calculation.
Using Pydantic for request validation.
Keeping the implementation lightweight and avoiding unnecessary abstractions.
Verifying predictions against all eight supplied reference examples.

The application and its tests were run locally to verify the implementation.

Conversation Link

ChatGPT conversation:

[ADD SHAREABLE CHATGPT CONVERSATION LINK HERE]

The conversation contains the development process, debugging discussions and explanations of implementation decisions.