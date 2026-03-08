document.addEventListener("DOMContentLoaded", function(){
    let selectedRow= null;

    document.querySelectorAll(".viewAppBtn").forEach(btn => {
        btn.addEventListener("click", function(){
            const row= this.closest("tr");
            selectedRow = row;
            document.getElementById("applicationId").value= row.dataset.appId;

            //pet details 
            document.getElementById("petName").textContent= row.dataset.petname || "-";
            document.getElementById("petSpecies").textContent = row.dataset.petspecies || "-";
            document.getElementById("petAge").textContent = row.dataset.petage || "-";
            document.getElementById("petGender").textContent = row.dataset.petgender || "-";
            document.getElementById("petBreed").textContent = row.dataset.petbreed || "-";
            document.getElementById("petDescription").textContent = row.dataset.petdescription || "-";
            document.getElementById("petLocation").textContent = row.dataset.petlocation || "-";
            document.getElementById("petFee").textContent = row.dataset.petfee || "-";
            document.getElementById("petPhoto").src = row.dataset.petphoto || "";

            //Adopter details 
            document.getElementById("adopterName").textContent = row.dataset.adopter || "-";
            document.getElementById("homeOwnership").textContent = row.dataset.home || "-";
            document.getElementById("dwellingType").textContent = row.dataset.dwelling || "-";
            document.getElementById("yardInfo").textContent = row.dataset.yard || "-";
            document.getElementById("otherPets").textContent = row.dataset.otherpets || "-";
            document.getElementById("childrenHousehold").textContent = row.dataset.children || "-";
            document.getElementById("adoptionReason").textContent = row.dataset.reason || "-";

            //highlight selected row 
            document.querySelectorAll("table tbody tr").forEach(r => r.style.background = "");
            row.style.background = "#f0f8ff";
        });
    });

    document.getElementById("reviewForm").addEventListener("submit", function(e){
        if(!selectedRow){
            e.preventDefault();
            document.getElementById("reviewMessage").textContent="Please select an application first.";
            document.getElementById("reviewMessage").className="error";
        }
    });
});